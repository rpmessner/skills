#!/usr/bin/env python3
"""Clear check results and failed-check logs of finished builds.

`builds/<ticket>/gates.json` and `gate-fail-*.log` are ignored by git. A ticket's files are cleared only
when the ticket is closed, every pull request for it is merged, both happened at least 14 days ago, and
the file itself is at least that old. Files already tracked in history are left alone. Dry run unless
--apply."""
import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys

# Fixed until docket's project settings expose a cleanup time; then read it from there.
KEEP_DAYS = 14
LOOKUP_ERRORS = (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError)
CHECK_FILES = re.compile(r'gates\.json|gate-fail-[0-9]+\.log')


def git(repo, *args):
    return subprocess.run(['git', '-C', str(repo), *args], stdout=subprocess.PIPE, check=True).stdout


def docket_ticket(repo):
    def read(ticket):
        result = subprocess.run(['docket', 'show', ticket, '--json'], cwd=repo, capture_output=True, text=True)
        return json.loads(result.stdout) if result.returncode == 0 else None
    return read


def github_pulls(repo):
    def read():
        out = subprocess.run(['gh', 'pr', 'list', '--state', 'all', '--limit', '1000', '--json',
                              'headRefName,state,mergedAt'], cwd=repo, check=True,
                             capture_output=True, text=True).stdout
        return json.loads(out)
    return read


def parse_time(text):
    value = datetime.fromisoformat(text.replace('Z', '+00:00'))
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


def finished_at(ticket, info, pulls):
    """When the ticket's close and every pull request's merge are all done, or None."""
    if not info or info.get('status') != 'closed' or not info.get('closed'):
        return None
    mine = [p for p in pulls if re.search(rf'(?<![A-Za-z0-9.]){re.escape(ticket)}(?![A-Za-z0-9.])',
                                          p.get('headRefName') or '')]
    if not mine or any(p.get('state') != 'MERGED' or not p.get('mergedAt') for p in mine):
        return None
    return max([parse_time(info['closed']), *(parse_time(p['mergedAt']) for p in mine)])


def candidates(repo):
    tracked = {Path(os.fsdecode(raw)) for raw in git(repo, 'ls-files', '-z', '--', 'builds').split(b'\0') if raw}
    for folder in sorted((repo / 'builds').glob('*')):
        if not folder.is_dir() or folder.is_symlink():
            continue
        for path in sorted(folder.iterdir()):
            relative = path.relative_to(repo)
            if CHECK_FILES.fullmatch(path.name) and relative not in tracked and path.is_file() \
                    and not path.is_symlink():
                yield folder.name, path


def run(repo, *, apply=False, now=None, tickets=None, pulls=None, quiet=False):
    """Return the files cleared (or, without apply, that would be).

    Only tickets with a check file at least KEEP_DAYS old are looked up. A failed lookup keeps the files."""
    repo = repo.resolve()
    now = now or datetime.now(timezone.utc)
    cutoff = now - timedelta(days=KEEP_DAYS)
    old = [(ticket, path) for ticket, path in candidates(repo)
           if datetime.fromtimestamp(path.stat().st_mtime, timezone.utc) <= cutoff]
    if not old:
        return []
    tickets = tickets or docket_ticket(repo)
    pulls = pulls or github_pulls(repo)
    decisions, cleared, listing = {}, [], []
    for ticket, path in old:
        if ticket not in decisions:
            try:
                if not listing:
                    listing.append(pulls())
                done = finished_at(ticket, tickets(ticket), listing[0])
                decisions[ticket] = done is not None and done <= cutoff
            except LOOKUP_ERRORS as error:
                if not quiet:
                    print(f'skipped {ticket}: lookup failed: {error}', file=sys.stderr)
                decisions[ticket] = False
        if decisions[ticket]:
            try:
                if apply:
                    path.unlink()
            except OSError:
                continue
            cleared.append(path)
    return cleared


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--repo', type=Path, default=Path.cwd(), help='ticket checkout (default: current folder)')
    parser.add_argument('--apply', action='store_true', help='delete the files; without it, only report')
    args = parser.parse_args(argv)
    cache = []

    def pulls():
        if not cache:
            cache.append(github_pulls(args.repo)())
        return cache[0]
    for path in run(args.repo.expanduser(), apply=args.apply, pulls=pulls):
        print(f'{"cleared" if args.apply else "would clear"} {path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
