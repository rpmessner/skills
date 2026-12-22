#!/usr/bin/env python3
"""Preview or apply a sweep of Git worktrees."""
import argparse
from collections import Counter
from contextlib import ExitStack
from dataclasses import dataclass, replace
from functools import lru_cache
import json
import os
from pathlib import Path
import re
import runpy
import stat
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import loop_record


@dataclass(frozen=True)
class Tree:
    path: Path
    tip: str
    branch: str
    locked: bool = False
    prunable: bool = False


@dataclass(frozen=True)
class Decision:
    action: str
    reason: str
    untracked_groups: tuple[tuple[str, int], ...] = ()


# Ordered guards for an inspected worktree. Only the adapter executes actions.
RULES = (
    ('main', 'keep', 'main checkout'),
    ('locked', 'keep', 'locked worktree'),
    ('live', 'keep', 'live Herdr terminal'),
    ('unknown terminals', 'keep', 'cannot verify Herdr terminals'),
    ('current', 'keep', 'current working directory'),
    ('open record', 'keep', 'named by an open loop record'),
    ('detached', 'keep', 'detached HEAD'),
    ('protected', 'keep', 'base branch'),
    ('unpublished missing', 'keep', 'missing worktree with commits not on any remote branch'),
    ('prunable', 'prune', 'missing worktree (prunable registration)'),
    ('unsafe path', 'keep', 'missing or unsafe worktree path'),
    ('index', 'keep', 'hidden or unmerged index entries'),
    ('operation', 'keep', 'Git operation in progress'),
    ('changes', 'keep', 'uncommitted changes'),
    ('untracked', 'keep', 'untracked or ignored files'),
    ('merged', 'remove', 'merged into the remote base'),
    ('unpublished', 'keep', 'commits not on any remote branch'),
    ('unknown base', 'keep', 'remote base not available'),
    ('recorded', 'keep', 'worktree named by a loop record'),
    ('not legacy', 'keep', 'unmerged and not at a legacy sibling path'),
    ('destination', 'keep', 'migration destination already exists or is unsafe'),
    ('no migration', 'keep', 'unmerged; use --move to migrate'),
    ('migration', 'move', 'unmerged, on a remote branch, clean and idle'),
)


def decide(facts):
    return next(Decision(action, reason) for flag, action, reason in RULES if flag in facts)


def command(*args, **kwargs):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs).stdout


def git(repo, *args, **kwargs):
    return os.fsdecode(command('git', '-C', repo, *args, **kwargs)).removesuffix('\n')


def worktrees(repo):
    result = []
    for record in git(repo, 'worktree', 'list', '--porcelain', '-z').split('\0\0'):
        if record:
            fields = dict(item.partition(' ')[::2] for item in record.split('\0') if item)
            result.append(Tree(Path(fields['worktree']), fields.get('HEAD', ''), fields.get('branch', ''),
                               'locked' in fields, 'prunable' in fields))
    return result


def within(path, tree):
    return path == tree or tree in path.parents


def terminal_paths():
    """Cover launch cwd and the current foreground cwd; fail closed if Herdr can't answer."""
    paths = []
    rows = json.loads(command('hc', 'ls', '--all', '--json', timeout=10))['terminals']
    if not isinstance(rows, list):
        raise ValueError('invalid hc terminal list')
    for row in rows:
        address = row['address']
        if '/' in address or row['state'] == 'finished':
            continue
        info = json.loads(command('hc', 'get', address, '--json', timeout=10))
        if info['address'] != address or info['state'] not in ('live', 'finished'):
            raise ValueError('invalid hc terminal detail')
        if info['state'] == 'finished':
            continue
        launch = row['cwd'] or info['cwd']
        foreground = (info.get('foreground') or {}).get('cwd')
        if not launch and not foreground:
            raise ValueError(f'missing hc working directory for {address}')
        for cwd in (row['cwd'], info['cwd'], foreground):
            if not cwd:
                continue
            path = Path(cwd)
            if not path.is_absolute():
                raise ValueError('invalid hc working directory')
            paths.append((address, path.resolve()))
    return paths


ERRORS = (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError, subprocess.SubprocessError)


def terminal_snapshot():
    try:
        return terminal_paths()
    except ERRORS as exc:
        print(f'worktree sweep: cannot verify Herdr terminals: {error_text(exc)}', file=sys.stderr)
        return None


def idle_issue(tree, terminals):
    if terminals is None:
        return 'cannot verify Herdr terminals'
    for addr, cwd in terminals:
        if within(cwd, tree):
            return f'live Herdr terminal {addr}'
    return ''


def refs(repo, names):
    remote = dict(line.split(' ', 1) for line in git(repo, 'for-each-ref', '--format=%(refname) %(objectname)',
                                                     'refs/remotes/').splitlines())
    prefix = 'refs/remotes/origin/'
    if names is None and prefix + 'HEAD' in remote:
        default = git(repo, 'symbolic-ref', prefix + 'HEAD').removeprefix(prefix)
        names = default, default
    protected = {f'refs/heads/{name}' for name in ('main', 'master', *(names or ()))}
    base = prefix + names[1] if names else ''
    return protected, (base, remote[base]) if base in remote else None


def ancestor(repo, tip, base):
    result = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', tip, base], capture_output=True)
    if result.returncode not in (0, 1):
        result.check_returncode()
    return result.returncode == 0


def on_remote(repo, tip):
    return bool(git(repo, 'for-each-ref', '--count=1', '--contains=' + tip, '--exclude=refs/remotes/*/HEAD',
                    '--format=%(refname)', 'refs/remotes/'))


def recorded_paths(*repos):
    """Index recorded paths; the value is true if any naming loop is still open."""
    paths = {}
    for repo in set(repos):
        try:
            folders = list((repo / 'builds').iterdir())
        except FileNotFoundError:
            continue
        for folder in folders:
            if not folder.is_dir():
                continue
            try:
                text = (folder / 'loop.md').read_text()
            except FileNotFoundError:
                continue
            raw = loop_record.fields(text).get('Worktree')
            if not raw:
                continue
            path = Path(raw.strip()).expanduser()
            if not path.is_absolute():
                continue
            path = path.resolve()
            try:
                ended = loop_record.current_stage(loop_record.parse_stage_log(text)) == 'end'
            except (ValueError, AttributeError, KeyError, TypeError):
                ended = False
            paths[path] = paths.get(path, False) or not ended
    return paths


def destination(repo, tree):
    return repo.with_name(repo.name + '-worktrees') / tree.path.name


def untracked_group(entry):
    parts = entry.rstrip('/').split('/')
    for depth, part in enumerate(parts[:-1]):
        if part == '__pycache__':
            return '**/__pycache__/'
        if part in ('.pi', 'node_modules'):
            return ('**/' if depth else '') + part + '/'
    return parts[0] + ('/' if len(parts) > 1 or entry.endswith('/') else '')


# Full matches against worktree-relative Git paths. Root-specific rules take precedence.
DISPOSABLE = (
    (re.compile(r'\.pi/.+', re.DOTALL), '.pi', 'Pi build runtime'),
    (re.compile(r'target/.+', re.DOTALL), 'target', 'docket Cargo build output'),
    (re.compile(r'(?:[^/]+/)*__pycache__/(?:[^/]+/)*[^/]+\.pyc'), None, 'regenerable Python bytecode'),
)


def docket_origin(repo):
    origin = git(repo, 'config', '--local', '--default', '', '--get', 'remote.origin.url')
    return bool(re.fullmatch(r'(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)'
                             r'rpmessner/docket(?:\.git)?/?', origin, re.IGNORECASE))


def untracked_entries(path, *options):
    return [entry for entry in git(path, 'ls-files', '-z', '--others', *options).split('\0') if entry]


def disposable_entries(path, entries, is_docket):
    @lru_cache(maxsize=None)
    def real_directory(parts):
        if not parts:
            return True
        directory = path.joinpath(*parts)
        return (real_directory(parts[:-1]) and stat.S_ISDIR(directory.lstat().st_mode)
                and not os.path.lexists(directory / '.git'))

    @lru_cache(maxsize=None)
    def disposable_root(root):
        if root == 'target':
            manifest = path / 'Cargo.toml'
            if not is_docket or not manifest.is_file() or manifest.is_symlink():
                return False
            ignored = subprocess.run(['git', '-C', path, 'check-ignore', '-q', 'target/'],
                                     capture_output=True)
            if ignored.returncode == 1:
                return False
            ignored.check_returncode()
        return not git(path, '--literal-pathspecs', 'ls-files', '-z', '--', root)

    for entry in entries:
        if entry.endswith('/'):
            return False  # Git lists an embedded repository as one opaque directory entry.
        for pattern, root, _ in DISPOSABLE:
            if pattern.fullmatch(entry):
                break
        else:
            return False
        parts = tuple(entry.split('/'))
        if (root and not disposable_root(root)) or (root is None and '.pi' in parts[:-1]):
            return False
        if not real_directory(parts[:-1]) or not stat.S_ISREG(path.joinpath(*parts).lstat().st_mode):
            return False
    return True


def discard_unignored_files(path, entries):
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    with ExitStack() as tree:
        root = os.open(path, flags)
        tree.callback(os.close, root)
        for entry in entries:
            *parents, filename = entry.split('/')
            with ExitStack() as opened:
                parent = root
                for part in parents:
                    parent = os.open(part, flags, dir_fd=parent)
                    opened.callback(os.close, parent)
                if not stat.S_ISREG(os.stat(filename, dir_fd=parent, follow_symlinks=False).st_mode):
                    raise ValueError(f'disposable entry changed: {entry!a}')
                os.unlink(filename, dir_fd=parent)


def inspect(repo, tree, terminals, branches, records, migrate, *, inventory=False, is_docket=False):
    path = tree.path
    facts = set()
    if path == repo:
        facts.add('main')
    if tree.locked:
        facts.add('locked')
    issue = idle_issue(path, terminals)
    if issue:
        facts.add('unknown terminals' if terminals is None else 'live')
    if within(Path.cwd(), path):
        facts.add('current')
    if not path.is_dir() or path.resolve() != path or tree.prunable:
        facts.add('unsafe path')
        if records.get(path):
            facts.add('open record')
    if not tree.branch.startswith('refs/heads/'):
        facts.add('detached')
    protected, base = branches
    if tree.branch in protected:
        facts.add('protected')
    if facts:
        decision = decide(facts)
        if decision.reason == 'live Herdr terminal':
            return Decision('keep', issue)
        if (facts == {'unsafe path'} and tree.prunable and not os.path.lexists(path)
                and git(repo, 'rev-parse', '--verify', tree.branch) == tree.tip):
            return decide({'prunable' if on_remote(repo, tree.tip) else 'unpublished missing'})
        return decision
    if (git(path, 'rev-parse', '--show-toplevel') != str(path)
            or git(path, 'rev-parse', '--path-format=absolute', '--git-common-dir') != str(repo / '.git')):
        return decide({'unsafe path'})
    if any(item and not item.startswith('H ') for item in git(path, 'ls-files', '-vz').split('\0')):
        return decide({'index'})
    gitdir = Path(git(path, 'rev-parse', '--absolute-git-dir'))
    if any((gitdir / name).exists() for name in ('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD',
                                                 'rebase-apply', 'rebase-merge', 'sequencer', 'BISECT_START')):
        return decide({'operation'})
    # Keep ignored files too: unlike status, worktree remove can discard them.
    status = git(path, '--no-optional-locks', 'status', '--porcelain=v1', '-z', '-uno', '--ignore-submodules=none')
    if status:
        return decide({'changes'})
    entries = untracked_entries(path)
    groups = tuple(sorted(Counter(map(untracked_group, entries)).items())) if inventory else ()
    if not disposable_entries(path, entries, is_docket):
        return replace(decide({'untracked'}), untracked_groups=groups)
    if records.get(path):
        return replace(decide({'open record'}), untracked_groups=groups)
    if base and ancestor(repo, tree.tip, base[1]):
        return replace(decide({'merged'}), untracked_groups=groups)
    if not on_remote(repo, tree.tip):
        facts.add('unpublished')
    if not base:
        facts.add('unknown base')
    if path in records:
        facts.add('recorded')
    if path.parent != repo.parent:
        facts.add('not legacy')
    target = destination(repo, tree)
    if target.parent.is_symlink() or (target.parent.exists() and not target.parent.is_dir()) or os.path.lexists(target):
        facts.add('destination')
    facts.add('migration' if migrate else 'no migration')
    return replace(decide(facts), untracked_groups=groups)


def delete_merged(repo, branch, tip, base):
    if not base or not ancestor(repo, tip, base[1]):
        return
    if any(tree.branch == branch for tree in worktrees(repo)):
        raise ValueError('branch still checked out')
    # Compare both the removed worktree tip and the remote base at deletion time.
    data = f'verify {base[0]} {base[1]}\ndelete {branch} {tip}\n'.encode()
    git(repo, 'update-ref', '--no-deref', '--stdin', input=data)


def error_text(exc):
    return os.fsdecode(exc.stderr).strip() if getattr(exc, 'stderr', None) else str(exc)


def sweep(repo, names, *, records_repo=None, apply=False, move=False):
    if not (repo / '.git').is_dir() or any(key in os.environ for key in
                                           ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_INDEX_FILE')):
        raise ValueError('expected a main checkout without Git overrides')
    trees = worktrees(repo)
    if not trees or trees[0].path != repo:
        raise ValueError('expected the main checkout')
    branches = refs(repo, names)
    migrating = not apply or move
    records_root = records_repo or repo
    records = recorded_paths(repo, records_root)
    terminals = terminal_snapshot()
    is_docket = docket_origin(repo)

    def check(tree, snapshot, base_refs, paths):
        try:
            return inspect(repo, tree, snapshot, base_refs, paths, migrating,
                           inventory=not apply, is_docket=is_docket)
        except ERRORS as exc:
            return Decision('keep', f'cannot verify worktree: {error_text(exc)}')

    plan = [(tree, check(tree, terminals, branches, records)) for tree in trees]
    # Git's prune is repository-wide. Run it only if every prunable registration
    # is safe and the set is unchanged.
    prunable = {tree for tree in trees if tree.prunable}
    prune_plan = {tree for tree, decision in plan if decision.action == 'prune'}
    if prune_plan:
        if prune_plan != prunable:
            plan = [(tree, Decision('keep', 'global prune would touch a protected registration')
                     if decision.action == 'prune' else decision) for tree, decision in plan]
        elif apply:
            fresh = worktrees(repo)
            live = terminal_snapshot()
            records = recorded_paths(repo, records_root)
            if (prunable == {tree for tree in fresh if tree.prunable}
                    and all(check(tree, live, branches, records).action == 'prune' for tree in prune_plan)):
                git(repo, 'worktree', 'prune', '--expire=now')
            else:
                plan = [(tree, Decision('keep', 'prunable registrations changed during sweep')
                         if decision.action == 'prune' else decision) for tree, decision in plan]

    counts = Counter()
    for tree, decision in plan:
        action, reason = decision.action, decision.reason
        target = destination(repo, tree)
        if apply and action in ('remove', 'move'):
            branches = refs(repo, names)
            is_docket = docket_origin(repo)
            fresh = next((row for row in worktrees(repo) if row.path == tree.path), None)
            records = recorded_paths(repo, records_root)
            if fresh != tree or check(tree, terminal_snapshot(), branches, records) != decision:
                action, reason = 'keep', 'worktree safety checks changed during sweep'
            elif action == 'move':
                target.parent.mkdir(exist_ok=True)
                git(repo, 'worktree', 'move', tree.path, target)
            else:
                try:
                    # Clear only approved non-ignored files; leave Git's non-forced removal checks in place.
                    unignored = untracked_entries(tree.path, '--exclude-standard')
                    if unignored:
                        if not disposable_entries(tree.path, unignored, is_docket):
                            raise ValueError('untracked files changed during sweep')
                        if any(row.startswith('160000 ') for row in git(tree.path, 'ls-files', '--stage', '-z').split('\0')):
                            raise ValueError('worktree contains a submodule')
                        discard_unignored_files(tree.path, unignored)
                        if check(tree, terminal_snapshot(), refs(repo, names), recorded_paths(repo, records_root)) != decision:
                            raise ValueError('worktree safety checks changed during sweep')
                    git(repo, 'worktree', 'remove', tree.path)
                except (OSError, ValueError) as exc:
                    action, reason = 'keep', f'cannot remove worktree: {error_text(exc)}'
                else:
                    delete_merged(repo, tree.branch, tree.tip, branches[1])
        action = 'remove' if action == 'prune' else action
        counts[action] += 1
        verb = 'kept' if action == 'keep' else f'{action}d' if apply else f'would {action}'
        suffix = f' -> {target}' if action == 'move' else ''
        print(f'{verb} {tree.path}{suffix}: {reason}')
        for group, count in decision.untracked_groups:
            print(f'  {group!a}: {count}')
    print(f'Summary: remove={counts["remove"]} move={counts["move"]} keep={counts["keep"]}')
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path)
    parser.add_argument('--apply', action='store_true', help='execute removal; otherwise only preview')
    parser.add_argument('--move', action='store_true', help='also migrate eligible sibling worktrees with --apply')
    args = parser.parse_args()
    # Use the same branch and linked code checkout policy as dispatch.
    sync = runpy.run_path(str(Path(__file__).with_name('sync-main.py')))
    try:
        ticket_repo = args.repo.resolve(strict=True)
        has_docket = (ticket_repo / 'docket.toml').is_file()
        with ExitStack() as locks:
            if args.apply:
                with sync['in_checkout'](ticket_repo):
                    code, names = locks.enter_context(sync['locked_project'](expected=None if has_docket else (None, None)))
            else:
                code, names = sync['project'](ticket_repo) if has_docket else (None, None)
            sweep(code or ticket_repo, names, records_repo=ticket_repo, apply=args.apply, move=args.move)
    except (*ERRORS, sync['Refused']) as exc:
        parser.exit(1, f'worktree sweep: {error_text(exc)}\n')


if __name__ == '__main__':
    main()
