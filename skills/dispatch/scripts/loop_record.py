#!/usr/bin/env python3
"""Read and append validated updates to a dispatch loop.md record."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys

_SCRIPTS = str(Path(__file__).resolve().parent)
if _SCRIPTS not in sys.path:
    sys.path.insert(0, _SCRIPTS)
from docket_query import query
import model_fallback as fallback


LABELS = ('Build name', 'Worktree', 'Branch', 'Base SHA', 'Coordinator', 'Author', 'Model',
          'Brief', 'Report', 'Round HEAD', 'Previous terminal', 'Terminal', 'Retiring design tip')


def read(ticket, text):
    result = read_record(ticket, text)
    for key in ('Worktree', 'Report', 'Brief'):
        if result.get(key, '').startswith('~/'):
            result[key] = os.path.expanduser(result[key])
    return result


def read_record(ticket, text):
    data = query('doc', 'show', 'loop', ticket)
    if data is None or 'state' not in data:
        # Legacy docket: parse the locked snapshot, including repeated Design lines.
        result = fields(text)
        phase = 'launched' if 'Launch' in result or 'Terminal' in result else 'prepared'
        result['State'] = 'round ' + phase if 'Round HEAD' in result else phase
        result['Design'] = re.findall(r'^- Design: *(.*)$', text, re.M)
        return result

    if data['ticket'] != ticket or not data['state']:
        raise ValueError(f'invalid build record for {ticket}')
    for key in ('tickets', 'design'):
        if not isinstance(data[key], list) or not all(isinstance(v, str) for v in data[key]):
            raise ValueError(f'invalid loop {key}')
    result = {'Tickets': ' '.join(data['tickets']), 'Design': data['design'], 'State': data['state']}
    for label in LABELS:
        value = data.get(label.lower().replace(' ', '_'))
        if value is not None:
            if not isinstance(value, str):
                raise ValueError(f'invalid loop {label}')
            result[label] = value
    if data.get('fix_rounds') is not None:
        result['Fix rounds'] = str(data['fix_rounds'])
    return apply_restarts(result, text)


def fields(text):
    return apply_restarts(dict(re.findall(r'^- ([\w ]+): (.+)$', text, re.M)), text)


def current_report(text):
    return os.path.expanduser(fields(text).get('Report', ''))


def reviewed(text, report):
    # Docket keeps repeated Reviewed lines in unknown, including earlier rounds.
    return any(path == str(report) for path in re.findall(r'^- Reviewed: (.+) at \S+$', text, re.M))


def apply_restarts(result, text):
    # Docket rejects duplicate Model, Launch, Terminal and Coordinator fields.
    # Model, harness and coordinator switches carry into later rounds; only the
    # active attempt owns a terminal.
    harness = re.search(r'^- Harness: (.+)$', text, re.M)
    if harness:
        result['Harness'] = harness[1]
    harnesses = re.findall(r'^- (?:Restart|Fallback|Switch) harness: (.+)$', text, re.M)
    if harnesses:
        result['Harness'] = harnesses[-1]
    models = re.findall(r'^- (?:Restart|Fallback|Switch) model: (.+)$', text, re.M)
    if models:
        result['Model'] = models[-1]
    coordinators = re.findall(r'^- Switch coordinator: (.+)$', text, re.M)
    if coordinators:
        result['Coordinator'] = coordinators[-1]
    current = text.rpartition('\n- Round HEAD: ')[2]
    _, restart, attempt = current.rpartition('\n- Restart: ')
    if restart:
        terminal = re.search(r'^- Terminal: (.+)$', attempt, re.M)
        if terminal:
            result['Terminal'] = terminal[1]
        else:
            result.pop('Terminal', None)  # hc run may fail before returning an address
            terminal = re.search(r'^- Restart terminal: (.+)$', attempt, re.M)
            if terminal:
                result['Terminal'] = terminal[1]
    return result


def output(*args, **kwargs):
    return subprocess.check_output(args, text=True, **kwargs).strip()


def main_checkout(tree):
    common = Path(output('git', '-C', str(tree), 'rev-parse', '--path-format=absolute', '--git-common-dir'))
    return common.parent


def check_model(model):
    harness, name = fallback.parse(model)
    if not fallback.valid(model):
        raise ValueError('expected --model provider/model or agy:model')
    if harness == 'agy':
        try:
            listed = fallback.agy_models()
        except (OSError, subprocess.SubprocessError) as exc:
            raise ValueError(f'cannot verify model {model} with agy models: {exc}') from exc
        if name not in listed:
            raise ValueError(f'agy models does not list {name}')
        return harness, name
    provider, _, model_id = name.partition('/')
    if (provider, model_id) == ('provider', 'model'):
        raise ValueError('pi --list-models does not list provider/model')
    try:
        listing = output('pi', '--list-models', provider, stderr=subprocess.PIPE, timeout=15)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(f'cannot verify model {model} with pi --list-models: {exc}') from exc
    if not any(line.split()[:2] == [provider, model_id] for line in listing.splitlines()):
        raise ValueError(f'pi --list-models does not list {name}')
    return harness, name


def check_coordinator(address):
    if not re.fullmatch(r'[A-Za-z0-9][\w./:-]*', address):
        raise ValueError('expected a live hc address for --coordinator')
    try:
        info = json.loads(output('hc', 'get', address, '--json', stderr=subprocess.PIPE, timeout=10))
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        raise ValueError(f'coordinator {address} is not a live hc address') from exc
    if not isinstance(info, dict) or info.get('state') != 'live':
        raise ValueError(f'coordinator {address} is not live')
    if info.get('address') != address:
        raise ValueError(f'{address} is not a live hc address')


def check_terminal(address, ticket, worktree):
    if not re.fullmatch(r't[0-9a-z]+', address):
        raise ValueError('expected a live hc address for --terminal')
    try:
        info = json.loads(output('hc', 'get', address, '--json', stderr=subprocess.PIPE, timeout=10))
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        raise ValueError(f'terminal {address} is not a live hc address') from exc
    if not isinstance(info, dict) or info.get('state') != 'live':
        raise ValueError(f'terminal {address} is not live')
    if info.get('address') != address:
        raise ValueError(f'{address} is not a live hc address')
    labels = info.get('labels') or {}
    if not isinstance(labels, dict):
        raise ValueError(f'invalid labels for terminal {address}')
    if labels.get('role') == 'issue-chat':
        raise ValueError(f'terminal {address} is an issue-chat, not a build')
    if labels.get('scratch') == '1':
        raise ValueError(f'terminal {address} is a scratch terminal')
    if labels.get('ticket') != ticket:
        raise ValueError(f'terminal {address} does not carry label ticket={ticket}')
    cwd = info.get('cwd')
    if not cwd or not worktree or Path(cwd).resolve() != Path(worktree).resolve():
        raise ValueError(f'terminal {address} cwd does not match worktree {worktree}')


def replace_terminal(text, old_terminal, new_terminal):
    kept = re.sub(r'^- (?:Previous terminal|Terminal): .*\n?', '', text, flags=re.M)
    if kept and not kept.endswith('\n'):
        kept += '\n'
    lines = []
    if old_terminal and old_terminal != new_terminal:
        lines.append(f'- Previous terminal: {old_terminal}\n')
    lines.append(f'- Terminal: {new_terminal}\n')
    return kept + ''.join(lines)


def record_terminal(record, text, old_terminal, new_terminal):
    updated = replace_terminal(text, old_terminal, new_terminal)
    record.seek(0)
    record.write(updated)
    record.truncate()
    record.flush()
    return updated


def check_recovery(text):
    if '\n' in text or '\r' in text:
        raise ValueError('recovery note must be single-line')
    cleaned = text.strip()
    if not cleaned:
        raise ValueError('recovery note must be non-empty')
    return cleaned


def update(ticket, *, model=None, coordinator=None, recovery=None, terminal=None):
    if not re.fullmatch(r'[a-zA-Z0-9][\w.-]*', ticket):
        raise ValueError('invalid ticket')
    model_change = None
    additions = []
    if model is not None:
        model_change = check_model(model)
    if coordinator is not None:
        check_coordinator(coordinator)
        additions.append(('Switch coordinator', coordinator))
    if recovery is not None:
        additions.append(('Recovery', check_recovery(recovery)))
    if model_change is None and not additions and terminal is None:
        raise ValueError('specify at least one of --model, --coordinator, --terminal, or --recovery')
    loop = Path(output('docket', 'doc', 'path', 'loop', ticket, stderr=subprocess.PIPE, timeout=15))
    if not loop.exists():
        raise ValueError(f'no build recorded for {ticket}')
    with loop.open('r+') as record:
        fcntl.flock(record, fcntl.LOCK_EX | fcntl.LOCK_NB)
        text = record.read()
        current = read(ticket, text)
        if os.fstat(record.fileno()).st_nlink != 1 or current.get('Tickets', '').split()[:1] != [ticket]:
            raise ValueError(f'inspect existing build: {loop}')
        if terminal is not None:
            if current.get('Author') == 'coordinator':
                raise ValueError('coordinator change: cannot record a terminal')
            check_terminal(terminal, ticket, current.get('Worktree'))
        writes = []
        if model_change is not None:
            harness, name = model_change
            if harness == 'agy' or model.startswith('pi:') or current.get('Harness') == 'agy':
                writes.append(('Switch harness', harness))
            writes.append(('Switch model', name))
        writes.extend(additions)
        if terminal is not None:
            old_terminal = (current.get('Terminal') or '').split()
            old_addr = old_terminal[0] if old_terminal else None
            if old_addr == terminal:
                old_addr = current.get('Previous terminal')
            text = replace_terminal(text, old_addr, terminal)
            extra = ''.join(f'- {key}: {value}\n' for key, value in writes)
            record.seek(0)
            record.write(text + extra)
            record.truncate()
            record.flush()
            return
        if text and not text.endswith('\n'):
            record.write('\n')
        for key, value in writes:
            record.write(f'- {key}: {value}\n')
        record.flush()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    upd = commands.add_parser('update', help='append a model switch, coordinator change, terminal replacement or recovery note')
    upd.add_argument('ticket')
    upd.add_argument('--model', help='provider/model listed by pi --list-models, or agy:model listed by agy models')
    upd.add_argument('--coordinator', help='live hc address of the coordinator')
    upd.add_argument('--terminal', help='live hc address of the build terminal')
    upd.add_argument('--recovery', help='single-line recovery or error note')
    args = parser.parse_args()
    if Path.cwd().resolve() != main_checkout(Path.cwd()):
        raise ValueError('run from the ticket repo main checkout')
    if args.command == 'update':
        update(args.ticket, model=args.model, coordinator=args.coordinator,
               recovery=args.recovery, terminal=args.terminal)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
        print(f'loop_record: {exc}', file=sys.stderr)
        sys.exit(2)
