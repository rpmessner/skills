#!/usr/bin/env python3
"""Rewrite local build records whose only difference from the committed copy is the home folder.

Publishing writes the home folder as ~ in the committed copy; older writers left the full path in the
local one, so untouched records show as modified. A tracked record under the managed folders is
rewritten only when scrubbing its home folder gives exactly the committed bytes. Every other changed
file is listed and left alone. Dry run unless --apply."""
import argparse
import importlib.util
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('sync_main_records', HERE / 'sync-main.py')
sync_main = importlib.util.module_from_spec(_spec)
sys.path.insert(0, str(HERE))
_spec.loader.exec_module(sync_main)


def git(repo, *args):
    return subprocess.run(['git', '-C', str(repo), *args], stdout=subprocess.PIPE, check=True).stdout


def changed_records(repo):
    raw = git(repo, '--no-optional-locks', 'diff', '--no-renames', '--name-only', '-z', 'HEAD',
              '--', *sync_main.FOLDERS)
    return sorted(Path(os.fsdecode(name)) for name in raw.split(b'\0') if name)


def plan(repo):
    """Split changed managed records into (rewrite, untouched) lists of (path, new bytes or reason)."""
    rewrite, untouched = [], []
    for path in changed_records(repo):
        if not sync_main.managed(path):
            continue
        local = repo / path
        try:
            contents = local.read_bytes()
        except OSError:
            untouched.append((path, 'missing or unreadable locally'))
            continue
        committed = git(repo, 'show', f'HEAD:{path.as_posix()}')
        if sync_main.scrub(contents) == committed:
            rewrite.append((path, committed))
        else:
            untouched.append((path, 'differs beyond the home folder'))
    return rewrite, untouched


def run(repo, apply):
    rewrite, untouched = plan(repo)
    print(f'{repo}: rewrite: {len(rewrite)}, untouched: {len(untouched)}')
    for path, contents in rewrite:
        if apply:
            target = repo / path
            temporary = target.with_name(target.name + '.tilde-tmp')
            temporary.write_bytes(contents)
            os.chmod(temporary, target.stat().st_mode & 0o777)
            os.replace(temporary, target)
        print(f'  {"rewrote" if apply else "would rewrite"} {path}')
    for path, reason in untouched:
        print(f'  untouched {path} ({reason})')
    return len(rewrite)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--repo', action='append', type=Path,
                        help='ticket checkout to clean; repeat for several (default: current folder)')
    parser.add_argument('--apply', action='store_true', help='write the rewrites; without it, only report')
    args = parser.parse_args(argv)
    for repo in args.repo or [Path.cwd()]:
        run(repo.expanduser().resolve(), args.apply)
    return 0


if __name__ == '__main__':
    sys.exit(main())
