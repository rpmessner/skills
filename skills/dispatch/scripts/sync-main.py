#!/usr/bin/env python3
"""Fast-forward the main checkout without displacing local coordinator records."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


class Refused(Exception):
    pass


def git(*args, data=None):
    return subprocess.run(['git', *args], input=data, stdout=subprocess.PIPE, check=True).stdout


def line(*args):
    return os.fsdecode(git(*args).rstrip(b'\n'))


def default_branch():
    if line('rev-parse', '--show-toplevel') != str(Path.cwd()) or not Path('.git').is_dir():
        raise Refused('run at the root of the main checkout')
    if Path('.git/MERGE_HEAD').exists():
        raise Refused('merge in progress')
    head, _, advertised = line('ls-remote', '--symref', 'origin', 'HEAD').partition('\n')
    if not head.startswith('ref: refs/heads/'):
        raise Refused('cannot determine origin default branch')
    branch = head.split('/', 2)[2].split('\t')[0]
    if line('branch', '--show-current') != branch:
        raise Refused(f'expected default branch {branch}')
    return branch, advertised.partition('\t')[0]


def managed(path):
    return (len(path.parts) > 1 and path.parts[0] in ('tickets', 'questions', 'builds')
            and not (path.parts[0] == 'builds' and path.parts[2:3] == ('evidence',)))


def plan(target):
    changes = git('diff', '--raw', '--no-abbrev', '--no-renames', '-z', 'HEAD', target).split(b'\0')
    staged = set(git('diff', '--cached', '--no-renames', '--name-only', '-z').split(b'\0'))
    dirty = set(git('diff', '--no-renames', '--name-only', '-z').split(b'\0'))
    records, paths, messages = {}, [], []
    for meta, raw in zip(changes[::2], changes[1::2]):
        old, new, _, blob, status = meta[1:].split()
        path = Path(os.fsdecode(raw))
        if path.is_absolute() or '..' in path.parts or '.git' in path.parts:
            raise Refused(f'unsafe path: {path}')
        paths.append(path)
        for parent in reversed(path.parents):
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise Refused(f'blocking path: {parent}')
        if raw in staged or b'160000' in (old, new) or path.is_dir():
            raise Refused(f'cannot safely update {path}')
        if raw not in dirty and not (status == b'A' and os.path.lexists(path)):
            continue
        if not managed(path) or not path.is_file() or path.is_symlink() or not new.startswith(b'100'):
            raise Refused(f'local change blocks update: {path}')
        same = path.read_bytes() == git('cat-file', 'blob', blob)
        records[path] = new + b' ' + blob + b'\t' + raw + b'\0'
        messages.append(('dropped ' if same else 'kept ') + str(path))
    return records, paths, messages


def save(paths, scratch):
    missing = set()
    for path in paths:
        if os.path.lexists(path):
            backup = scratch / path
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, backup, follow_symlinks=False)
        else:
            missing.add(path)
            missing.update(parent for parent in path.parents if not parent.exists())
    return missing


def restore(paths, missing, scratch, head, target):
    current = line('rev-parse', 'HEAD')
    if current == target:
        git('update-ref', 'HEAD', head, target)
    elif current != head:
        raise Refused('HEAD moved concurrently')
    for path in paths:
        if path in missing:
            path.unlink(missing_ok=True)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            # Never copy through a symlink installed by the fast-forward.
            path.unlink(missing_ok=True)
            shutil.copy2(scratch / path, path, follow_symlinks=False)
    for directory in sorted(missing.difference(paths), key=lambda p: -len(p.parts)):
        if directory.exists():
            directory.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', nargs='?', default='.')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    os.chdir(args.repo)
    branch, target = default_branch()
    scratch = Path(tempfile.mkdtemp(prefix='sync-main-')).resolve()
    try:
        if scratch.is_relative_to(Path.cwd()):
            raise Refused('temporary storage must be outside checkout')
        if args.dry_run:
            os.environ['GIT_ALTERNATE_OBJECT_DIRECTORIES'] = str(Path('.git/objects').resolve())
            os.environ['GIT_OBJECT_DIRECTORY'] = str(scratch)
            git('fetch', '-q', '--no-write-fetch-head', '--no-tags', '--refmap=',
                '--no-auto-maintenance', '--no-recurse-submodules', 'origin', branch)
        else:
            git('fetch', '-q', 'origin', branch)
            target = line('rev-parse', 'FETCH_HEAD')
        sync(target, args.dry_run, scratch)
    except RecoveryFailed as error:
        sys.exit(f'rollback failed: {error}; backups retained in {scratch}')
    except BaseException:
        shutil.rmtree(scratch)
        raise
    shutil.rmtree(scratch)


class RecoveryFailed(Exception):
    pass


def sync(target, dry_run, scratch):
    head = line('rev-parse', 'HEAD')
    if head == target:
        print('already level', head)
        return
    if line('merge-base', head, target) != head:
        raise Refused('not a fast-forward')
    records, paths, messages = plan(target)
    if not dry_run:
        paths.extend([Path('.git/index'), Path('.git/ORIG_HEAD')])
        missing = save(paths, scratch)
        try:
            # Match incoming index entries so Git leaves live records in place.
            if records:
                git('update-index', '-z', '--index-info', data=b''.join(records.values()))
            git('merge', '--ff-only', '--no-autostash', '--no-overwrite-ignore', target)
            if line('rev-parse', 'HEAD') != target:
                raise Refused('HEAD does not match origin')
            for path in records:
                if path.is_symlink() or path.read_bytes() != (scratch / path).read_bytes():
                    raise Refused(f'record changed: {path}')
        except BaseException as error:
            try:
                restore(paths, missing, scratch, head, target)
            except BaseException as failure:
                raise RecoveryFailed(failure) from error
            sys.exit(f'failed; restored checkout: {error}')
    for message in messages:
        print(message)
    print('would sync' if dry_run else 'synced', target)


if __name__ == '__main__':
    try:
        main()
    except (Refused, subprocess.CalledProcessError, OSError) as error:
        print('refused:', error, file=sys.stderr)
        sys.exit(2)
