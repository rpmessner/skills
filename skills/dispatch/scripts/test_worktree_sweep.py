import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name('worktree_sweep.py')


class SweepTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / 'example repo'
        self.container = self.root / 'example repo-worktrees'
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1',
                        PATH=f'{self.root}:{os.environ["PATH"]}', HC_LIST='[]')
        self.git('init', '-qb', 'main', self.repo, cwd=self.root)
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'test@example.com')
        (self.repo / 'tracked').write_text('base\n')
        self.git('add', 'tracked')
        self.git('commit', '-qm', 'base')
        self.git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        self.git('symbolic-ref', 'refs/remotes/origin/HEAD', 'refs/remotes/origin/main')
        hc = self.root / 'hc'
        hc.write_text(f'#!{sys.executable}\n' + '''import json, os, sys
rows = json.loads(os.environ['HC_LIST'])
if sys.argv[1:] == ['ls', '--all', '--json']:
    print(json.dumps({'terminals': [{k: v for k, v in row.items() if k != 'foreground'} for row in rows]}))
elif sys.argv[1] == 'get':
    print(json.dumps(next(row for row in rows if row['address'] == sys.argv[2])))
else:
    sys.exit(2)
''')
        hc.chmod(0o755)

    def git(self, *args, cwd=None):
        return subprocess.check_output(['git', '-C', cwd or self.repo, *args], env=self.env, text=True).strip()

    def tree(self, name, *, legacy=False):
        path = (self.root if legacy else self.container) / name
        self.git('worktree', 'add', '-qb', name.replace(' ', '-'), path)
        return path

    def sweep(self, *options):
        result = subprocess.run([sys.executable, SCRIPT, self.repo, *options], cwd=self.repo, env=self.env,
                                text=True, capture_output=True, timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        return result.stdout

    def test_merged_worktree_is_only_removed_on_apply(self):
        tree = self.tree('merged')
        self.assertIn(f'would remove {tree}', self.sweep())
        self.assertTrue(tree.is_dir())
        self.assertIn('merged', self.git('branch', '--list', 'merged'))
        self.assertIn(f'removed {tree}', self.sweep('--apply'))
        self.assertFalse(tree.exists())
        self.assertEqual(self.git('branch', '--list', 'merged'), '')

    def test_keeps_prepared_worktree_until_its_loop_ends(self):
        self.env['HOME'] = str(self.root)
        for label in ('absolute', 'home-relative'):
            with self.subTest(path=label):
                tree = self.tree(label)
                path = tree if label == 'absolute' else Path('~') / tree.relative_to(self.root)
                loop = self.repo / 'builds' / label / 'loop.md'
                loop.parent.mkdir(parents=True)
                prepared = (f'# Loop: {label}\n- Worktree: {path}\n'
                            '- Stage log: {"kind":"stage","from":"select","to":"prepare"}\n')
                loop.write_text(prepared)
                reason = f'kept {tree}: named by an open loop record'
                self.assertIn(reason, self.sweep())
                self.assertIn(reason, self.sweep('--apply'))
                self.assertTrue(tree.is_dir())
                self.assertEqual(self.git('rev-parse', 'HEAD', cwd=tree), self.git('rev-parse', 'HEAD'))

                ended = prepared + '- Stage log: {"kind":"stage","from":"prepare","to":"end"}\n'
                loop.write_text(ended + '- Stage log: {\n')
                self.assertIn(reason, self.sweep())
                loop.write_text(ended)
                self.assertIn(f'would remove {tree}', self.sweep())
                self.assertIn(f'removed {tree}', self.sweep('--apply'))
                self.assertFalse(tree.exists())
                self.assertEqual(self.git('branch', '--list', label), '')

    def test_keeps_unsafe_worktrees_and_their_branches(self):
        dirty = self.tree('dirty')
        (dirty / 'tracked').write_text('edited\n')
        untracked = self.tree('untracked')
        (untracked / 'newfile').touch()
        ignored = self.tree('ignored')
        (self.repo / '.git/info/exclude').write_text('ignored-file\n')
        (ignored / 'ignored-file').touch()
        unpublished = self.tree('unpublished', legacy=True)
        self.git('commit', '-qm', 'local work', '--allow-empty', cwd=unpublished)
        (unpublished / '.pi').mkdir()
        (unpublished / '.pi/session.json').touch()
        live = self.tree('live')
        (live / 'sub').mkdir()
        (live / '.pi').mkdir()
        (live / '.pi/session.json').touch()
        self.env['HC_LIST'] = json.dumps([
            dict(address='t2', state='live', cwd=str(self.repo), foreground={'cwd': str(live / 'sub')}),
        ])
        locked = self.tree('locked')
        self.git('worktree', 'lock', '--reason', 'fixture lock', locked)
        detached = self.container / 'detached'
        self.git('worktree', 'add', '-q', '--detach', detached)
        hidden = self.tree('hidden')
        self.git('update-index', '--assume-unchanged', 'tracked', cwd=hidden)
        (hidden / 'tracked').write_text('not shown in status\n')

        result = self.sweep('--apply', '--move')
        for path, reason in ((self.repo, 'main checkout'), (dirty, 'uncommitted changes'),
                             (untracked, 'untracked or ignored files'), (ignored, 'untracked or ignored files'),
                             (unpublished, 'commits not on any remote branch'),
                             (live, 'live Herdr terminal t2'), (locked, 'locked worktree'),
                             (detached, 'detached HEAD'), (hidden, 'hidden or unmerged index entries')):
            with self.subTest(path=path.name):
                self.assertIn(f'kept {path}: {reason}', result)
                self.assertTrue(path.exists())
        self.assertEqual(self.git('rev-parse', 'refs/heads/unpublished'), self.git('rev-parse', 'HEAD', cwd=unpublished))
        self.assertIn('Summary: remove=0 move=0 keep=9', result)

    def test_preview_groups_entries_behind_untracked_keep(self):
        tree = self.tree('leftovers')
        (self.repo / '.git/info/exclude').write_text('__pycache__/\nnode_modules/\n')
        for name in ('src/__pycache__/a.pyc', 'lib/__pycache__/b.pyc', '.pi/session.json',
                     'node_modules/pkg/index.js', 'scratch/notes.txt', 'scratch/data.txt', 'draft\nname'):
            path = tree / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()

        self.assertIn(
            f'kept {tree}: untracked or ignored files\n'
            "  '**/__pycache__/': 2\n"
            "  '.pi/': 1\n"
            "  'draft\\nname': 1\n"
            "  'node_modules/': 1\n"
            "  'scratch/': 2\n",
            self.sweep(),
        )
        self.assertTrue(tree.is_dir())

    def test_disposable_entries_do_not_keep_merged_worktrees(self):
        self.git('remote', 'add', 'origin', 'git@github.com:rpmessner/docket.git')
        (self.repo / 'Cargo.toml').touch()
        self.git('add', 'Cargo.toml')
        self.git('commit', '-qm', 'Cargo manifest')
        self.git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        (self.repo / '.git/info/exclude').write_text('/target/\n__pycache__/\n')
        cases = (('python', 'src/__pycache__/a.pyc', '**/__pycache__/'),
                 ('runtime', '.pi/session.json', '.pi/'),
                 ('cargo', 'target/debug/output', 'target/'))
        trees = []
        for name, entry, group in cases:
            tree = self.tree(name)
            path = tree / entry
            path.parent.mkdir(parents=True)
            path.touch()
            trees.append((tree, path, group))

        preview = self.sweep()
        for tree, path, group in trees:
            with self.subTest(tree=tree.name, mode='preview'):
                self.assertIn(f'would remove {tree}: merged into the remote base\n  {group!r}: 1', preview)
                self.assertTrue(path.exists())
        result = self.sweep('--apply')
        for tree, _, _ in trees:
            with self.subTest(tree=tree.name, mode='apply'):
                self.assertIn(f'removed {tree}: merged into the remote base', result)
                self.assertFalse(tree.exists())

    def test_unexpected_entries_still_keep_worktrees(self):
        (self.repo / '.git/info/exclude').write_text('__pycache__/\n')
        external = self.root / 'external'
        external.mkdir()
        sentinel = external / 'saved.pyc'
        sentinel.write_text('keep me')
        entries = {}
        for name, entry in (('mixed', 'draft'), ('nested-pi', 'src/.pi/session.json'),
                            ('cache-draft', '__pycache__/notes.txt')):
            path = self.tree(name) / entry
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
            entries[name] = path
        draft = entries['mixed']
        (draft.parent / '.pi').mkdir()
        (draft.parent / '.pi/session.json').touch()

        linked_pi = self.tree('symlink-pi') / '.pi'
        linked_pi.symlink_to(external, target_is_directory=True)
        entries['symlink-pi'] = linked_pi
        linked_bytecode = self.tree('symlink-bytecode') / '__pycache__/link.pyc'
        linked_bytecode.parent.mkdir()
        linked_bytecode.symlink_to(sentinel)
        entries['symlink-bytecode'] = linked_bytecode
        nested = self.tree('nested-repo') / '__pycache__/embedded'
        nested.mkdir(parents=True)
        self.git('init', '-qb', 'main', cwd=nested)
        (nested / 'draft.pyc').touch()
        entries['nested-repo'] = nested / 'draft.pyc'

        tracked = self.tree('tracked-pi')
        (tracked / '.pi').mkdir()
        (tracked / '.pi/saved.txt').touch()
        self.git('add', '.pi/saved.txt', cwd=tracked)
        self.git('commit', '-qm', 'keep Pi file in Git', cwd=tracked)
        self.git('update-ref', 'refs/remotes/origin/main', self.git('rev-parse', 'HEAD', cwd=tracked))
        (tracked / '.pi/session.json').touch()
        entries['tracked-pi'] = tracked / '.pi/session.json'

        result = self.sweep('--apply')
        for name, path in entries.items():
            with self.subTest(tree=name):
                self.assertIn(f'kept {self.container / name}: untracked or ignored files', result)
                self.assertTrue(path.exists())
        self.assertTrue((draft.parent / '.pi/session.json').exists())
        self.assertEqual(sentinel.read_text(), 'keep me')

    def test_target_requires_ignored_root_cargo_output_from_docket(self):
        self.git('remote', 'add', 'origin', 'https://github.com/rpmessner/docket')
        exclude = self.repo / '.git/info/exclude'
        exclude.write_text('/target/\n')
        no_manifest = self.tree('no-manifest')
        (no_manifest / 'target').mkdir()
        (no_manifest / 'target/output').touch()
        self.assertIn(f'kept {no_manifest}: untracked or ignored files', self.sweep('--apply'))
        self.assertTrue((no_manifest / 'target/output').exists())

        (self.repo / 'Cargo.toml').touch()
        self.git('add', 'Cargo.toml')
        self.git('commit', '-qm', 'Cargo manifest')
        self.git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        cargo = self.tree('cargo')
        (cargo / 'target').mkdir()
        (cargo / 'target/output').touch()
        exclude.write_text('')
        self.assertIn(f'kept {cargo}: untracked or ignored files', self.sweep('--apply'))
        self.assertTrue((cargo / 'target/output').exists())

        exclude.write_text('target/\n')
        nested = self.tree('nested-target')
        (nested / 'src/target').mkdir(parents=True)
        (nested / 'src/target/output').touch()
        self.assertIn(f'kept {nested}: untracked or ignored files', self.sweep())
        self.assertTrue((nested / 'src/target/output').exists())

        self.git('remote', 'set-url', 'origin', 'https://github.com/other/docket.git')
        self.assertIn(f'kept {cargo}: untracked or ignored files', self.sweep('--apply'))
        self.assertTrue((cargo / 'target/output').exists())

    def test_migration_preserves_disposable_files(self):
        tree = self.tree('legacy-with-runtime', legacy=True)
        self.git('commit', '-qm', 'published work', '--allow-empty', cwd=tree)
        self.git('update-ref', 'refs/remotes/origin/legacy-with-runtime', self.git('rev-parse', 'HEAD', cwd=tree))
        (tree / '.pi').mkdir()
        (tree / '.pi/session.json').write_text('runtime')
        target = self.container / tree.name
        self.assertIn(f'moved {tree} -> {target}', self.sweep('--apply', '--move'))
        self.assertEqual((target / '.pi/session.json').read_text(), 'runtime')

    def test_move_requires_apply_and_only_moves_unrecorded_siblings(self):
        legacy = self.tree('legacy build', legacy=True)
        recorded = self.tree('recorded', legacy=True)
        for tree in (legacy, recorded):
            self.git('commit', '-qm', 'published work', '--allow-empty', cwd=tree)
            self.git('update-ref', 'refs/remotes/origin/' + tree.name.replace(' ', '-'), self.git('rev-parse', 'HEAD', cwd=tree))
        loop = self.repo / 'builds/fixture-1/loop.md'
        loop.parent.mkdir(parents=True)
        loop.write_text(f'- Worktree: {recorded}\n')

        preview = self.sweep()
        target = self.container / legacy.name
        self.assertIn(f'would move {legacy} -> {target}', preview)
        self.assertIn(f'kept {recorded}: named by an open loop record', preview)
        self.assertIn('Summary: remove=0 move=1 keep=2', preview)
        for options in (('--move',), ('--apply',)):
            self.sweep(*options)
            self.assertTrue(legacy.is_dir())
            self.assertFalse(target.exists())
        self.assertIn(f'moved {legacy} -> {target}', self.sweep('--move', '--apply'))
        self.assertTrue(target.is_dir())
        self.assertFalse(legacy.exists())
        self.assertTrue(recorded.is_dir())
        self.assertEqual(self.git('branch', '--show-current', cwd=target), 'legacy-build')

    def test_prunes_missing_registration_without_deleting_its_branch(self):
        tree = self.tree('missing')
        # Simulate an already-missing directory rather than using Git to unregister it.
        tree.rename(self.root / 'old-backup')
        loop = self.repo / 'builds/missing/loop.md'
        loop.parent.mkdir(parents=True)
        loop.write_text(f'- Worktree: {tree}\n- Stage log: {{"kind":"stage","to":"prepare"}}\n')
        self.assertIn(f'kept {tree}: named by an open loop record', self.sweep('--apply'))
        with loop.open('a') as record:
            record.write('- Stage log: {"kind":"stage","to":"end"}\n')
        self.assertIn(f'would remove {tree}: missing worktree', self.sweep())
        self.assertIn(str(tree), self.git('worktree', 'list', '--porcelain'))
        self.assertIn(f'removed {tree}: missing worktree', self.sweep('--apply'))
        self.assertNotIn(str(tree), self.git('worktree', 'list', '--porcelain'))
        self.assertIn('missing', self.git('branch', '--list', 'missing'))

    def test_sweeps_linked_code_against_its_configured_work_branch(self):
        tree = self.tree('work-only')
        self.git('commit', '-qm', 'landed on work', '--allow-empty', cwd=tree)
        self.git('update-ref', 'refs/remotes/origin/work', self.git('rev-parse', 'HEAD', cwd=tree))
        code = self.repo
        tickets = self.root / 'tickets'
        self.git('init', '-qb', 'main', tickets, cwd=self.root)
        (tickets / 'docket.toml').touch()
        docket = self.root / 'docket'
        policy = json.dumps(dict(default_branch='main', work_branch='work', code_repo=str(code)))
        docket.write_text(f'#!{sys.executable}\nimport sys\nassert sys.argv[1:] == ["branch", "--json"]\nprint({policy!r})\n')
        docket.chmod(0o755)
        recorded = self.tree('recorded', legacy=True)
        self.git('commit', '-qm', 'not landed', '--allow-empty', cwd=recorded)
        self.git('update-ref', 'refs/remotes/origin/recorded', self.git('rev-parse', 'HEAD', cwd=recorded))
        loop = tickets / 'builds/fixture-1/loop.md'
        loop.parent.mkdir(parents=True)
        loop.write_text(f'- Worktree: {recorded}\n')

        self.repo = tickets
        result = self.sweep('--apply', '--move')
        self.assertIn(f'removed {tree}', result)
        self.assertIn(f'kept {recorded}: named by an open loop record', result)
        self.assertFalse(tree.exists())
        self.assertTrue(recorded.exists())

    def test_failed_terminal_listing_keeps_merged_worktree(self):
        tree = self.tree('merged')
        self.env['HC_LIST'] = 'invalid JSON'
        self.assertIn(f'kept {tree}: cannot verify Herdr terminals', self.sweep('--apply'))
        self.assertTrue(tree.exists())
