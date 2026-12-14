#!/usr/bin/env python3
"""Prepare a docket build, then start it after the coordinator fills the brief."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time


TEMPLATE = Path(__file__).resolve().parents[1] / 'brief-template.md'


def output(*args, **kwargs):
    return subprocess.check_output(args, text=True, **kwargs).strip()


def git(tree, *args):
    return output('git', '-C', tree, *args)


def document(ticket, kind):
    flags = [] if kind == 'loop' else ['--next']
    path = Path(output('docket', 'doc', 'path', kind, ticket, *flags))
    if path.parent != Path.cwd() / 'builds' / ticket or path.resolve() != path:
        raise ValueError(f'unsafe {kind} path: {path}')
    return path


def main_checkout(tree):
    first = git(tree, 'worktree', 'list', '--porcelain', '-z').split('\0', 1)[0]
    return Path(first.removeprefix('worktree ')).resolve(strict=True)


def check_branch(tree, branch):
    default = subprocess.run(['git', '-C', tree, 'symbolic-ref', '-q', 'refs/remotes/origin/HEAD'],
                             capture_output=True, text=True, check=False)
    if default.returncode not in (0, 1):
        raise ValueError('cannot determine default branch')
    if branch in ('main', 'master', default.stdout.strip().removeprefix('refs/remotes/origin/')):
        raise ValueError(f'default branch: {branch}')


def check_tree(tree, branch):
    check_branch(tree, branch)
    actual = git(tree, 'branch', '--show-current')
    if not actual:
        raise ValueError('detached HEAD')
    if actual != branch:
        raise ValueError(f'expected branch {branch}, found {actual}')
    if tree == main_checkout(tree) or tree != Path(git(tree, 'rev-parse', '--show-toplevel')):
        raise ValueError('expected a separate worktree root')
    return git(tree, 'rev-parse', 'HEAD')


def available(name, tickets, tree):
    rows = json.loads(output('hc', 'ls', '--all', '--json'))['terminals']
    if not isinstance(rows, list):
        raise ValueError('invalid hc terminal list')
    for row in rows:
        if row.get('name') == name:
            raise ValueError(f'name in use: {name}')
        if row['state'] != 'finished' and Path(row['cwd']).resolve() == tree:
            raise ValueError(f'worktree in use: {tree}')
    # hc ls omits labels even in JSON. Ask the core to filter.
    for ticket in tickets:
        rows = json.loads(output('hc', 'ls', '--label', f'ticket={ticket}', '--json'))['terminals']
        if rows != []:
            raise ValueError(f'live or unreadable terminal listing for {ticket}')


def prepare(args):
    repo = Path.cwd()
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', args.name):
        raise ValueError('expected a kebab-case build name')
    tree = args.worktree.resolve(strict=True) if args.worktree else repo.parent / args.name
    tickets = [args.ticket, *args.also]
    if len(set(tickets)) != len(tickets):
        raise ValueError('duplicate ticket')
    available(args.name, tickets, tree)
    loop = document(args.ticket, 'loop')
    brief = document(args.ticket, 'brief')
    report = document(args.ticket, 'report')
    if any(p.exists() for p in (loop, brief, report)):
        raise ValueError(f'existing build documents in {loop.parent}; inspect before preparing')
    if brief.name.replace('brief', 'report', 1) != report.name:
        raise ValueError('brief and report rounds disagree')
    header, template = TEMPLATE.read_text().split('\n\n', 1)
    model = args.model or header.split(': ', 1)[1]
    coordinator = os.environ['HC_TERMINAL_ID']
    if not args.worktree:
        check_branch(repo, args.branch)
        if tree.exists() or tree.is_symlink():
            raise ValueError(f'worktree path in use: {tree}')
        git(repo, 'worktree', 'add', '--no-track', '-b', args.branch, tree)
    base = check_tree(tree, args.branch)
    text = template.format(tickets=', '.join(tickets), ticket=args.ticket, coordinator=coordinator,
                           worktree=tree, branch=args.branch, repo=repo, report=report,
                           base=base, name=args.name)
    fields = {'Build name': args.name, 'Tickets': ' '.join(tickets), 'Worktree': tree,
              'Branch': args.branch, 'Base SHA': base, 'Model': model, 'Brief': brief,
              'Report': report, 'Coordinator': coordinator, 'Fix rounds': 0}
    loop.parent.mkdir(parents=True, exist_ok=True)
    with loop.open('x') as record:
        record.write(f'# Loop: {args.ticket}\n\n')
        for key, value in fields.items():
            record.write(f'- {key}: {value}\n')
    with brief.open('x') as file:
        file.write(text)
    print(brief)


def note(record, key, value):
    record.write(f'- {key}: {value}\n')
    record.flush()


def confirm(address, record, deadline):
    last = None
    while time.monotonic() < deadline:
        row = json.loads(output('hc', 'get', address, '--json', timeout=deadline - time.monotonic()))
        state, turn = row['state'], row.get('turn', 0)
        status = (row.get('status') or {}).get('state')
        evidence = f'state={state} status={status} turn={turn}'
        if evidence != last:
            note(record, 'Startup', evidence)
            last = evidence
        if state != 'live' or time.monotonic() >= deadline:
            break
        if status == 'working' or turn >= 1:
            return
        # wait can return immediately for idle agents. Bound both wait and retry rate.
        then = time.monotonic()
        output('hc', 'wait', address, '--timeout', '1', '--json', timeout=deadline - then)
        time.sleep(max(0, min(then + 0.25, deadline) - time.monotonic()))
    raise ValueError(f'startup unconfirmed for {address}: {last}')


def start(ticket):
    loop = document(ticket, 'loop')
    with loop.open('r+') as record:
        fcntl.flock(record, fcntl.LOCK_EX | fcntl.LOCK_NB)
        fields = dict(re.findall(r'^- ([^:\n]+): (.+)$', record.read(), re.MULTILINE))
        if 'Launch' in fields or 'Terminal' in fields:
            raise ValueError(f'already attempted; inspect {loop}')
        name = fields['Build name']
        tickets = fields['Tickets'].split()
        if not tickets or tickets[0] != ticket or fields['Coordinator'] != os.environ['HC_TERMINAL_ID']:
            raise ValueError('ticket or coordinator mismatch')
        brief = Path(fields['Brief'])
        if brief.parent != loop.parent or brief.is_symlink():
            raise ValueError('unexpected brief path')
        text = brief.read_text()
        if not text.strip() or '<<FILL:' in text:
            raise ValueError(f'fill all slots in {brief}')
        tree = Path(fields['Worktree'])
        if check_tree(tree, fields['Branch']) != fields['Base SHA']:
            raise ValueError('worktree HEAD changed since prepare')
        available(name, tickets, tree)
        capacity = json.loads(output('docket', 'capacity', '--json'))
        if capacity['running'] is None:
            raise ValueError('Herdr unreadable; cannot check capacity')
        if not isinstance(capacity['next'], list) or ticket not in capacity['next']:
            raise ValueError(f'{ticket} not in docket capacity next')

        # Even a failed hc run can leave a live terminal. Never retry automatically.
        command = ['hc', 'run', '--bg', '--outlive-parent', '--json', '--name', name,
                   '--cwd', tree, '--label', f'ticket={ticket}', '--label', f'herdr.space={name}',
                   '--', 'env', f'DEVSERVE_OWNER={name}', 'pi', '--model', fields['Model'],
                   f'Read {brief} and do what it says.']
        note(record, 'Launch', 'attempted')
        deadline = time.monotonic() + 60
        try:
            address = json.loads(output(*command, timeout=60))['address']
            note(record, 'Terminal', address)
            print(address, flush=True)
            confirm(address, record, deadline)
            for other in tickets[1:]:
                output('docket', 'hold', other, '--reason', f'Built in the same build as {ticket}',
                       '--waits-on', ticket)
                note(record, 'Held', other)
        except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
            note(record, 'Check launch', exc)
            print(f'launch: {exc}; inspect {loop}, do not relaunch', file=sys.stderr)
            return 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    prep = commands.add_parser('prepare')
    prep.add_argument('--name', required=True)
    prep.add_argument('--branch', required=True)
    prep.add_argument('--also', nargs='+', action='extend', default=[])
    prep.add_argument('--worktree', type=Path)
    prep.add_argument('--model')
    for command in (prep, commands.add_parser('start')):
        command.add_argument('ticket')
    args = parser.parse_args()
    if Path.cwd() != main_checkout(Path.cwd()):
        raise ValueError('run from the ticket repo main checkout')
    if not os.environ.get('HC_TERMINAL_ID'):
        raise ValueError('run from the coordinator terminal')
    if args.command == 'prepare':
        prepare(args)
    else:
        return start(args.ticket)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
        print(f'launch: {exc}', file=sys.stderr)
        sys.exit(2)
