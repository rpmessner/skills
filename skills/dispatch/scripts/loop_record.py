#!/usr/bin/env python3
"""Read and append validated updates to a dispatch loop.md record: model and terminal
changes, the append-only stage and runner logs, and tally."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import NamedTuple

_SCRIPTS = str(Path(__file__).resolve().parent)
if _SCRIPTS not in sys.path:
    sys.path.insert(0, _SCRIPTS)
from docket_query import query
import model_fallback as fallback

REPO = Path(__file__).resolve().parents[3]
FACTORY_DIR = REPO / 'factory'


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


STAGE_LOG_PREFIX = '- Stage log: '
RUNNER_LOG_PREFIX = '- Runner: '
PHASE1_BUILDS = 10  # docs/specs/factory.md decision 6
TALLY_WINDOW = 5    # the last builds that must have no off-graph step


class StageGraph(NamedTuple):
    stages: frozenset
    edges: dict
    wildcard: frozenset
    events: tuple
    design_gates: dict


def _targets(to):
    if isinstance(to, str):
        return [to]
    if isinstance(to, list):
        return [edge['stage'] for edge in to if isinstance(edge, dict) and isinstance(edge.get('stage'), str)]
    return []


def _check_factory():
    # Imported lazily: the other dispatch scripts import this module and never need the factory.
    checks = str(REPO / 'scripts')
    if checks not in sys.path:
        sys.path.append(checks)
    import check_factory
    return check_factory


def stage_graph(factory_dir=FACTORY_DIR):
    """Read the transitions and events from the factory; the factory is validated first."""
    check_factory = _check_factory()
    errors = check_factory.check_factory(str(factory_dir))
    if errors:
        raise ValueError('factory invalid: ' + '; '.join(errors))
    manifest = check_factory.parse_yaml_mapping(
        (Path(factory_dir) / 'factory.yaml').read_text(encoding='utf-8'))
    blueprint = manifest['blueprint']
    stages = blueprint['stages']
    edges = {'start': frozenset(_targets(blueprint['start']['to']))}
    design_gates = {}
    for name, stage in stages.items():
        edges[name] = frozenset(_targets(stage.get('to')))
        for gname, gate in (stage.get('gates') or {}).items():
            if isinstance(gate, dict) and gate.get('x-approval') == 'design':
                design_gates[name] = gname
    house = manifest.get('x-house') or {}
    abandon = house.get('abandon') or {}
    to = abandon.get('to')
    wildcard = frozenset([to]) if abandon.get('from') == '*' and isinstance(to, str) else frozenset()
    return StageGraph(frozenset(stages), edges, wildcard, tuple(house.get('stageEvents') or ()), design_gates)


def classify(graph, frm, to):
    if to in graph.edges.get(frm, frozenset()):
        return 'allowed'
    if frm != 'start' and to in graph.wildcard:
        return 'allowed'
    return 'off-graph'


def utc_now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def parse_stage_log(text):
    return [json.loads(line[len(STAGE_LOG_PREFIX):])
            for line in text.splitlines() if line.startswith(STAGE_LOG_PREFIX)]


def parse_runner_log(text):
    """Read Runner records in file order, independently of the stage log."""
    return [json.loads(line[len(RUNNER_LOG_PREFIX):])
            for line in text.splitlines() if line.startswith(RUNNER_LOG_PREFIX)]


def current_stage(entries):
    for entry in reversed(entries):
        if entry.get('kind') == 'stage':
            return entry['to']
    return None


def _note(label, value):
    if value is None or '\n' in value or '\r' in value:
        raise ValueError(f'{label} must be single-line')
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f'{label} must be non-empty')
    return cleaned


def _ticket(ticket):
    if not re.fullmatch(r'[a-zA-Z0-9][\w.-]*', ticket):
        raise ValueError('invalid ticket')
    return ticket


def _docket(*args):
    proc = subprocess.run(['docket', *args], text=True, capture_output=True, timeout=15)
    if proc.returncode:
        detail = (proc.stderr or proc.stdout).rstrip('\n')
        raise ValueError(f'docket {args[0]} failed: {detail}')
    return proc.stdout


def _docket_stage(ticket):
    return json.loads(_docket('show', ticket, '--json')).get('stage')


def _set_docket_stage(ticket, before, target):
    errors = []
    for attempt in range(2):
        try:
            _docket('stage', ticket, target)
            return
        except (OSError, subprocess.SubprocessError, ValueError) as exc:
            errors.append(str(exc))
            if not isinstance(exc, ValueError):
                break
        try:
            observed = _docket_stage(ticket)
        except (OSError, subprocess.SubprocessError, ValueError, AttributeError) as exc:
            errors.append(f'could not read docket stage back: {exc}')
            break
        if observed == target:
            return
        if observed != before:
            errors.append(f'docket stage changed from {before!r} to {observed!r}, not {target!r}')
            break
        if attempt == 0:
            time.sleep(2)
    raise ValueError('\n'.join(errors))


@contextmanager
def _locked_loop(ticket):
    loop = Path(_docket('doc', 'path', 'loop', ticket).strip())
    if not loop.exists():
        raise ValueError(f'no build recorded for {ticket}')
    with loop.open('a+', encoding='utf-8') as record:
        fcntl.flock(record, fcntl.LOCK_EX | fcntl.LOCK_NB)
        record.seek(0)
        text = record.read()
        if os.fstat(record.fileno()).st_nlink != 1 or fields(text).get('Tickets', '').split()[:1] != [ticket]:
            raise ValueError(f'inspect existing build: {loop}')
        yield record, text


def _append_entry(ticket, make_entry):
    """Append one stage log entry under the loop lock. A stage entry sets the docket stage first,
    so an unconfirmed stage change leaves the record unchanged; the append only adds to the end.
    If the append failed after docket's stage was set, docket is one stage ahead: retrying that
    same change appends it without setting docket again, and anything else names the retry."""
    with _locked_loop(ticket) as (record, text):
        entries = parse_stage_log(text)
        current = current_stage(entries)
        docket_stage = _docket_stage(ticket)
        entry = make_entry(current)
        half_written = entry['kind'] == 'stage' and docket_stage == entry['to']
        if entries and docket_stage != current and not half_written:
            hint = ''
            if isinstance(docket_stage, str) and docket_stage:
                hint = (f'; if a change to {docket_stage} was half written, finish it first: '
                        f'loop_record.py stage {ticket} --to {docket_stage} --reason R --evidence E --foreman ADDR')
            raise ValueError(f'docket stage {docket_stage!r} does not match last logged stage {current!r}{hint}')
        if entry['kind'] == 'stage' and not (entries and half_written):
            _set_docket_stage(ticket, docket_stage, entry['to'])
        if text and not text.endswith('\n'):
            record.write('\n')
        record.write(STAGE_LOG_PREFIX + json.dumps(entry) + '\n')
        record.flush()
    return entry


# The moves that say "the gate passed" and "the review is clean" for the branch head they were made at
# (docs/specs/merge-types.md, decision 10). Only these carry `head`; an entry without it still parses.
HEAD_MOVES = frozenset({('build', 'review'), ('review', 'publish')})


def record_stage(ticket, to, *, reason, evidence, foreman, head=None):
    """Log a stage change. Off-graph moves are recorded, but an already logged end is refused.
    `head` is the full SHA of the build branch at the move; only HEAD_MOVES record it."""
    _ticket(ticket)
    if head is not None and not re.fullmatch(r'[0-9a-f]{40}', head):
        raise ValueError('head must be a full 40-character commit SHA')
    graph = stage_graph()
    if to != 'end' and to not in graph.stages:
        raise ValueError(f'unknown stage {to!r}')
    reason, evidence = _note('reason', reason), _note('evidence', evidence)
    check_coordinator(foreman)

    def make(current):
        if current == to == 'end':
            raise ValueError(f'{ticket}: end is already logged')
        # A ticket's loop keeps every build's log; a stage after end starts its next build.
        frm = 'start' if current in (None, 'end') else current
        entry = {'at': utc_now(), 'kind': 'stage', 'from': frm, 'to': to, 'graph': classify(graph, frm, to),
                 'reason': reason, 'evidence': evidence, 'foreman': foreman}
        if to == 'build' and entry['graph'] == 'allowed' and frm in graph.design_gates:
            entry['gate'] = graph.design_gates[frm]
        if head is not None and (frm, to) in HEAD_MOVES:
            entry['head'] = head
        return entry
    return _append_entry(ticket, make)


# docs/specs/factory-runner.md, decision 22
HOLD_CAUSES = ('missing-rule', 'timeout', 'result-unknown', 'agent-failed', 'launch-failed',
               'install-failed', 'usage-limit', 'rebuild', 'owner')
RECOVERY_OUTCOMES = ('resume', 'owner', 'abandon')
EVENT_DETAILS = {'hold': ('cause', 'state', 'fact', 'recovery'), 'recovery': ('outcome', 'resume_at')}


def record_event(ticket, event, *, foreman, reason=None, evidence=None, legacy=False, **details):
    """Append one event without moving the docket stage. Legacy --event rows lack decision-22 fields."""
    _ticket(ticket)
    graph = stage_graph()
    if event not in graph.events:
        raise ValueError(f'unknown event {event!r}; expected one of {", ".join(graph.events)}')
    unexpected = details.keys() - set(EVENT_DETAILS.get(event, ()))
    if unexpected:
        raise ValueError(f'unexpected fields for {event}: {", ".join(sorted(unexpected))}')
    fields = {key: _note(key, value) for key, value in details.items()}
    required = ['reason', 'evidence']
    if event == 'hold' and not legacy:
        cause = fields.get('cause')
        if cause is not None and cause not in HOLD_CAUSES:
            raise ValueError(f'unknown hold cause {cause!r}; expected one of {", ".join(HOLD_CAUSES)}')
        required = ['cause', 'state', 'fact']
    if event == 'recovery' and not legacy:
        outcome = fields.get('outcome')
        if outcome is not None and outcome not in RECOVERY_OUTCOMES:
            raise ValueError(f'unknown recovery outcome {outcome!r}; expected one of {", ".join(RECOVERY_OUTCOMES)}')
        required.append('outcome')
        if outcome == 'resume':
            required.append('resume_at')
        elif 'resume_at' in fields:
            raise ValueError('resume_at is only for recovery outcome resume')
    for key, value in (('reason', reason), ('evidence', evidence)):
        if value is not None:
            fields[key] = _note(key, value)
    missing = [key for key in required if key not in fields]
    if missing:
        raise ValueError(f'{event} event requires {", ".join(missing)}')
    check_coordinator(foreman)

    def make(current):
        return {'at': utc_now(), 'kind': 'event', 'event': event, 'stage': current,
                'foreman': foreman, **fields}
    return _append_entry(ticket, make)


# docs/specs/factory-runner.md, decision 23
RUNNER_FIELDS = {
    'watch': {'entry_at': str, 'from': str, 'coordinator_to': str, 'runner_to': (str, type(None)),
              'agree': bool, 'facts': list, 'runner_version': str, 'factory_digest': str},
    'agent': {'worker': str, 'harness': str, 'model': str, 'terminal': str, 'round': int,
              'head': str, 'inputs': list},
    'result': {'worker': str, 'path': str, 'outcome': str},
}


def record_runner(ticket, kind, details):
    """Append one runner fact without reading or updating the docket stage."""
    _ticket(ticket)
    schema = RUNNER_FIELDS.get(kind)
    if schema is None:
        raise ValueError(f'unknown runner kind {kind!r}; expected one of {", ".join(RUNNER_FIELDS)}')
    if not isinstance(details, dict):
        raise ValueError(f'{kind} runner fields must be a JSON object')
    missing = schema.keys() - details.keys()
    if missing:
        raise ValueError(f'{kind} runner record requires {", ".join(sorted(missing))}')
    unexpected = details.keys() - schema.keys()
    if unexpected:
        raise ValueError(f'unexpected fields for {kind}: {", ".join(sorted(unexpected))}')
    for key, expected in schema.items():
        types = expected if isinstance(expected, tuple) else (expected,)
        if type(details[key]) not in types:
            raise ValueError(f'{kind} runner field {key} must be {" or ".join(t.__name__ for t in types)}')

    with _locked_loop(ticket) as (record, text):
        entry = {'at': utc_now(), 'kind': kind, **details}
        line = RUNNER_LOG_PREFIX + json.dumps(entry, allow_nan=False) + '\n'
        record.write(('\n' if text and not text.endswith('\n') else '') + line)
        record.flush()
    return entry


def tally(paths):
    """Phase-1 progress over loop records, plus Phase W agreement when watch rows exist."""
    builds = []
    watch = {'agree': 0, 'disagree': 0, 'no_row': []}
    for path in map(Path, paths):
        text = path.read_text(encoding='utf-8')
        for entry in parse_runner_log(text):
            if entry['kind'] != 'watch':
                continue
            watch['agree' if entry['agree'] else 'disagree'] += 1
            if entry['runner_to'] is None:
                watch['no_row'].append({'ticket': path.parent.name, **entry})
        stages = [e for e in parse_stage_log(text) if e.get('kind') == 'stage']
        if not stages:
            continue
        first = stages[0]
        builds.append({
            'ticket': path.parent.name,
            'first_at': first['at'],
            'whole_flow': first['from'] == 'start' and first['to'] == 'select'
            and any(e['to'] == 'close-out' for e in stages),
            'off_graph': sum(1 for e in stages if e['graph'] == 'off-graph'),
        })
    builds.sort(key=lambda b: (b['first_at'], b['ticket']))
    last = builds[-TALLY_WINDOW:]
    summary = {
        'builds': len(builds),
        'whole_flow': sum(1 for b in builds if b['whole_flow']),
        'off_graph_steps': sum(b['off_graph'] for b in builds),
        'off_graph_builds': sum(1 for b in builds if b['off_graph']),
        'last5': {'builds': len(last),
                  'clean': len(last) == TALLY_WINDOW and all(b['off_graph'] == 0 for b in last)},
    }
    if watch['agree'] or watch['disagree']:
        summary['watch'] = watch
    return summary


def tally_text(summary):
    last = summary['last5']
    lines = [
        f"builds with a stage log: {summary['builds']}",
        f"whole flow (select through close-out): {summary['whole_flow']} of {PHASE1_BUILDS}",
        f"off-graph steps: {summary['off_graph_steps']} in {summary['off_graph_builds']} builds",
        f"last 5 builds clean: {'yes' if last['clean'] else 'no'} ({last['builds']} of {TALLY_WINDOW} available)",
    ]
    if 'watch' in summary:
        watch = summary['watch']
        lines.append(f"runner watch: {watch['agree']} agree, {watch['disagree']} disagree "
                     f"({len(watch['no_row'])} with no matching row)")
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    upd = commands.add_parser('update', help='append a model switch, coordinator change, terminal replacement or recovery note')
    upd.add_argument('ticket')
    upd.add_argument('--model', help='provider/model listed by pi --list-models, or agy:model listed by agy models')
    upd.add_argument('--coordinator', help='live hc address of the coordinator')
    upd.add_argument('--terminal', help='live hc address of the build terminal')
    upd.add_argument('--recovery', help='single-line recovery or error note')
    stg = commands.add_parser('stage', help='log a stage change and set the docket stage')
    stg.add_argument('ticket')
    stg.add_argument('--to', required=True, help='factory stage name, or end to abandon')
    stg.add_argument('--reason', required=True)
    stg.add_argument('--evidence', required=True)
    stg.add_argument('--foreman', required=True, help='live hc address of the foreman')
    stg.add_argument('--head', help='full SHA of the build branch; only for build -> review and review -> publish')
    evt = commands.add_parser('event', help='log a fallback, recovery, hold or needs-coordinator event')
    evt.add_argument('ticket')
    evt.add_argument('event', nargs='?', help='hold, recovery, fallback or needs-coordinator')
    evt.add_argument('--event', dest='legacy_event', help='legacy event syntax')
    evt.add_argument('--reason')
    evt.add_argument('--evidence')
    evt.add_argument('--foreman', default=os.environ.get('HC_TERMINAL_ID', ''),
                     help='live hc address of the foreman (default: current terminal)')
    for keys in EVENT_DETAILS.values():
        for key in keys:
            evt.add_argument('--' + key.replace('_', '-'))
    run = commands.add_parser('runner', help='append a watch, agent or result record')
    run.add_argument('ticket')
    run.add_argument('kind')
    run.add_argument('fields', metavar='JSON', type=json.loads, help='JSON object of fields for this kind')
    tal = commands.add_parser('tally', help='stage progress and runner watch agreement over loop records')
    tal.add_argument('paths', nargs='*', help='loop.md files; default builds/*/loop.md')
    args = parser.parse_args()
    if Path.cwd().resolve() != main_checkout(Path.cwd()):
        raise ValueError('run from the ticket repo main checkout')
    if args.command == 'update':
        update(args.ticket, model=args.model, coordinator=args.coordinator,
               recovery=args.recovery, terminal=args.terminal)
    elif args.command == 'stage':
        entry = record_stage(args.ticket, args.to, reason=args.reason, evidence=args.evidence,
                             foreman=args.foreman, head=args.head)
        print(f"{args.ticket}: {entry['from']} -> {entry['to']} ({entry['graph']})")
    elif args.command == 'event':
        if bool(args.event) == bool(args.legacy_event):
            evt.error('specify an event name, either positional or with --event')
        details = {key: getattr(args, key) for keys in EVENT_DETAILS.values() for key in keys
                   if getattr(args, key) is not None}
        entry = record_event(args.ticket, args.event or args.legacy_event, reason=args.reason,
                             evidence=args.evidence, foreman=args.foreman,
                             legacy=bool(args.legacy_event) and not details, **details)
        print(f"{args.ticket}: {entry['event']} at {entry['stage']}")
    elif args.command == 'runner':
        entry = record_runner(args.ticket, args.kind, args.fields)
        print(f"{args.ticket}: runner {entry['kind']}")
    elif args.command == 'tally':
        paths = [Path(p) for p in args.paths] or sorted(Path('builds').glob('*/loop.md'))
        print(tally_text(tally(paths)))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
        print(f'loop_record: {exc}', file=sys.stderr)
        sys.exit(2)
