#!/usr/bin/env python3
"""Regenerate the model's tables from the code, check both configs with TLC, and
list every place a rule breaks. Exit 0 when every finding is KNOWN and no known
finding is GONE; exit 1 on any NEW or GONE line, and on a TLC error.

Each finding is one line: config | rule | where the build is | what the log says.
Lines in known-findings.txt are marked KNOWN, others NEW; a known line that no
longer appears is marked GONE."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tables  # noqa: E402  (also puts the dispatch scripts on sys.path)
import loop_record  # noqa: E402

SPEC = 'FactoryStageLog'
CONFIGS = ('NoFaults', 'OneFault')
TLC = ('http:tla2tools[url=https://github.com/tlaplus/tlaplus/releases/download/v1.7.4/tla2tools.jar,'
       'checksum=sha256:936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88]@1.7.4')
JAVA = 'java@temurin-25'


def toolchain():
    jar, java = os.environ.get('TLA2TOOLS'), os.environ.get('JAVA')
    if jar:
        return jar, java or 'java'

    def mise(*args):
        return subprocess.run(['mise', *args], text=True, capture_output=True, cwd=HERE)
    try:
        found = mise('where', TLC), mise('which', 'java', '--tool', JAVA)
        if any(r.returncode for r in found):
            installed = mise('install', JAVA, TLC)
            if installed.returncode:
                raise OSError(installed.stderr.strip())
            found = mise('where', TLC), mise('which', 'java', '--tool', JAVA)
        if any(r.returncode for r in found):
            raise OSError(' '.join(r.stderr.strip() for r in found))
    except OSError as exc:
        sys.exit(f'check: cannot find TLC 1.7.4 with mise ({exc}); '
                 'or set TLA2TOOLS to tla2tools.jar and JAVA to a Java 11+ binary')
    return str(Path(found[0].stdout.strip()) / 'tla2tools.jar'), found[1].stdout.strip()


def run_tlc(jar, java, config, folder):
    proc = subprocess.run(
        [java, '-XX:+UseParallelGC', '-cp', jar, 'tlc2.TLC', '-continue', '-workers', '1',
         '-config', f'{config}.cfg', f'{SPEC}.tla'],
        cwd=folder, text=True, capture_output=True, timeout=600)
    return proc.stdout + proc.stderr


def findings(out, graph):
    """One (rule, pos, logged-or-stage) per distinct state that breaks a rule."""
    found = set()
    for block in re.split(r'^Error: Invariant ', out, flags=re.M)[1:]:
        rule = block.split(' ', 1)[0]
        last = re.split(r'^State \d+: .*$', block, flags=re.M)[-1]
        state = dict(re.findall(r'^/\\ (\w+) = (.*)$', last, re.M))
        if rule == 'OnGraph':
            entries = re.findall(r'<<"([^"]+)", "([^"]+)">>', state['logged'])
            labels = ('wayfinder:research',) if state['kind'] == '"research"' else ()
            bad = [f'{frm} -> {to}' for frm, to in entries
                   if loop_record.classify(graph, frm, to, labels=labels) != 'allowed']
            found.add((rule, state['pos'].strip('"'), 'logs ' + ', '.join(bad)))
        else:
            found.add((rule, state['pos'].strip('"'), 'log says ' + state['stage'].strip('"')))
    return found


def factory_rows():
    """The runner rows of factory/factory.yaml. Mutants replace this."""
    check_factory = loop_record._check_factory()
    manifest = check_factory.parse_yaml_mapping(
        (loop_record.FACTORY_DIR / 'factory.yaml').read_text(encoding='utf-8'))
    return manifest['x-runner']['rows']


def _names(value):
    return [value] if isinstance(value, str) else list(value or [])


def regate_findings(rows):
    """An approval refused for stale or missing gates must regate, then approve again (sk-xr6.106).

    Needs both rows from awaiting_approve on approval_gates_stale: regate_passes -> merging with
    `approved` as the first effect, regate_fails -> reviewing. A row that skips the regate guard
    sends a stale head to the merge guard, which refuses it."""
    want = {'regate_passes': ('merging', 'approved'), 'regate_fails': ('reviewing', 'log_review')}
    found, unguarded = {}, []
    for row in rows:
        if row.get('from') != 'awaiting_approve' or 'approval_gates_stale' not in _names(row.get('event')):
            continue
        keys = [key for key in want if key in _names(row.get('guard'))]
        for key in keys:
            found[key] = row
        if not keys:
            unguarded.append(row)
    lines = []
    for key, (to, first) in want.items():
        row = found.get(key)
        if row is None:
            lines.append(f'Table | ApprovalRegate | build is awaiting_approve | no {key} row on approval_gates_stale')
        elif row.get('to') != to or _names(row.get('effects'))[:1] != [first]:
            lines.append(f'Table | ApprovalRegate | build is awaiting_approve | {key} row goes to '
                         f"{row.get('to')} with {_names(row.get('effects'))}, not {to} with {first} first")
    for row in unguarded:
        lines.append('Table | ApprovalRegate | build is awaiting_approve | approval_gates_stale row '
                     f"to {row.get('to')} has no regate guard")
    return lines


def collect(show=print, *, model=None):
    """Check every config and return its finding lines. Mutants can supply model text.

    The tables render into each temp folder, never into the checkout: only main() writes the
    committed FactoryTables.tla, so a run that is killed mid-mutant cannot leave a mutated copy behind."""
    if model is None:
        model = (HERE / f'{SPEC}.tla').read_text(encoding='utf-8')
    tables_text = tables.render()
    graph = loop_record.stage_graph()
    jar, java = toolchain()
    seen = set(regate_findings(factory_rows()))
    for config in CONFIGS:
        with tempfile.TemporaryDirectory() as folder:
            shutil.copy(HERE / f'{config}.cfg', folder)
            (Path(folder) / 'FactoryTables.tla').write_text(tables_text, encoding='utf-8')
            (Path(folder) / f'{SPEC}.tla').write_text(model, encoding='utf-8')
            out = run_tlc(jar, java, config, folder)
        done = re.search(r'^(\d+) states generated, (\d+) distinct states found, 0 states left', out, re.M)
        if not done or re.search(r'^Error: (?!Invariant |The behavior up to this point)', out, re.M):
            print(out)
            sys.exit(f'check: TLC did not finish {config}; this is an error in the model or the '
                     'toolchain, not a finding')
        rows = [f'{config} | {rule} | build is {pos} | {detail}' for rule, pos, detail in sorted(findings(out, graph))]
        show(f'{config}: {done[2]} distinct states, {len(rows)} states break a rule')
        seen.update(rows)
    return seen


def known_findings():
    return {line.strip() for line in (HERE / 'known-findings.txt').read_text().splitlines()
            if line.strip() and not line.startswith('#')}


def main():
    # The committed table is the unmutated render, so it is byte-identical on every run.
    (HERE / 'FactoryTables.tla').write_text(tables.render(), encoding='utf-8')
    seen, known = collect(), known_findings()
    for line in sorted(seen):
        print(('  KNOWN ' if line in known else '  NEW   ') + line)
    for line in sorted(known - seen):
        print('  GONE  ' + line)
    if seen - known or known - seen:
        print('check: findings differ from known-findings.txt')
    elif seen:
        print('check: only the known findings')
    else:
        print('check: no rule breaks')
    return 1 if seen - known or known - seen else 0


if __name__ == '__main__':
    sys.exit(main())
