import fcntl
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import loop_record

SCRIPT = str(Path(__file__).resolve().with_name('loop_record.py'))
BASE_LOOP = """# Loop: demo-1

- Build name: demo-build
- Tickets: demo-1
- Worktree: /tmp/demo-build
- Branch: feat/demo-1
- Base SHA: abcdef1
- Coordinator: t1
- Model: openai-codex/gpt-6.3-astra
- Brief: /tmp/brief.md
- Report: /tmp/report.md
- Fix rounds: 0
- Design: None: nothing a user sees changes.
- Launch: attempted
- Terminal: t2
"""
BASE_DATA = dict(
    ticket='demo-1',
    tickets=['demo-1'],
    build_name='demo-build',
    worktree='/tmp/demo-build',
    branch='feat/demo-1',
    base_sha='abcdef1',
    coordinator='t1',
    model='openai-codex/gpt-6.3-astra',
    brief='/tmp/brief.md',
    report='/tmp/report.md',
    fix_rounds=0,
    design=['None: nothing a user sees changes.'],
    state='launched',
    terminal='t2',
)


class LoopRecordTest(unittest.TestCase):
    def test_only_word_characters_and_spaces_in_field_names(self):
        for separator in ('-', '.', '/', '\t', '\u00a0', '🚀'):
            with self.subTest(separator=separator):
                text = f'- Base SHA: abc\n- Base{separator}SHA: ignored\n'
                self.assertEqual(loop_record.fields(text), {'Base SHA': 'abc'})

    def test_restart_overlays_docket_and_legacy_fields_until_next_round(self):
        text = ('- Model: first/model\n- Launch: attempted\n- Terminal: t9\n'
                '- Restart: first retry\n- Restart model: second/model\n- Restart terminal: t10\n'
                '- Restart: second retry\n')
        data = dict(ticket='demo-1', tickets=['demo-1'], design=[], state='launched',
                    terminal='t9', model='first/model')
        with patch.object(loop_record, 'query', return_value=data):
            for read in (loop_record.fields, lambda text: loop_record.read('demo-1', text)):
                self.assertNotIn('Terminal', read(text))
                retry = text + '- Restart terminal: t11\n'
                self.assertEqual(read(retry)['Terminal'], 't11')
                self.assertEqual(read(retry)['Model'], 'second/model')
            data.update(terminal='t12', state='round launched')
            later = '- Model: first/model\n' + retry[retry.index('- Restart:'):] + '- Round HEAD: abc\n- Terminal: t12\n'
            for fields in (loop_record.fields(later), loop_record.read('demo-1', later)):
                self.assertEqual(fields['Terminal'], 't12')
                self.assertEqual(fields['Model'], 'second/model')

    def test_fallback_model_overlays_recorded_model(self):
        text = ('- Model: first/model\n- Launch: attempted\n- Terminal: t9\n'
                '- Fallback model: second/model\n')
        data = dict(ticket='demo-1', tickets=['demo-1'], design=[], state='launched',
                    terminal='t9', model='first/model')
        with patch.object(loop_record, 'query', return_value=data):
            for read in (loop_record.fields, lambda t: loop_record.read('demo-1', t)):
                self.assertEqual(read(text)['Model'], 'second/model')
                later = text + '- Restart model: third/model\n'
                self.assertEqual(read(later)['Model'], 'third/model')

    def test_switch_and_fallback_models_and_coordinator_overlay(self):
        text = (
            '- Model: first/model\n- Coordinator: t1\n- Launch: attempted\n- Terminal: t9\n'
            '- Fallback model: second/model\n'
            '- Switch model: third/model\n'
            '- Switch coordinator: t20\n'
        )
        data = dict(ticket='demo-1', tickets=['demo-1'], design=[], state='launched',
                    terminal='t9', model='first/model', coordinator='t1')
        with patch.object(loop_record, 'query', return_value=data):
            for read in (loop_record.fields, lambda t: loop_record.read('demo-1', t)):
                parsed = read(text)
                self.assertEqual(parsed['Model'], 'third/model')
                self.assertEqual(parsed['Coordinator'], 't20')
                after_fallback = text + '- Fallback model: fourth/model\n'
                self.assertEqual(read(after_fallback)['Model'], 'fourth/model')
                after_restart = after_fallback + '- Restart model: fifth/model\n'
                self.assertEqual(read(after_restart)['Model'], 'fifth/model')

    def test_last_nonempty_value_wins(self):
        text = '- Report: old\n- Report: new: path-a\n- Report: \n- Rév_2: ok\n'
        self.assertEqual(loop_record.fields(text), {'Report': 'new: path-a', 'Rév_2': 'ok'})

    def test_terminal_after_restart_wins_over_restart_terminal(self):
        text = (
            '- Model: first/model\n- Launch: attempted\n'
            '- Restart: first retry\n- Restart terminal: t10\n'
            '- Previous terminal: t10\n- Terminal: t11\n'
        )
        data = dict(ticket='demo-1', tickets=['demo-1'], design=[], state='launched',
                    previous_terminal='t10', terminal='t11', model='first/model')
        with patch.object(loop_record, 'query', return_value=data):
            for read in (loop_record.fields, lambda t: loop_record.read('demo-1', t)):
                parsed = read(text)
                self.assertEqual(parsed['Previous terminal'], 't10')
                self.assertEqual(parsed['Terminal'], 't11')


class LoopRecordCliTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / 'repo'
        self.docs = self.repo / 'builds' / 'demo-1'
        self.loop = self.docs / 'loop.md'
        self.log = self.root / 'calls'
        self.log.touch()
        self.env = dict(
            os.environ,
            PATH=f'{self.root}:{os.environ["PATH"]}',
            LOG=str(self.log),
        )
        subprocess.run(['git', 'init', '-q', '-b', 'main', str(self.repo)], check=True)
        subprocess.run(
            ['git', '-C', str(self.repo), '-c', 'user.name=Test', '-c', 'user.email=test@example.org',
             'commit', '-qm', 'base', '--allow-empty'],
            check=True,
        )
        self.docs.mkdir(parents=True)
        self.loop.write_text(BASE_LOOP)
        for name in ('docket', 'pi', 'hc', 'agy'):
            stub = self.root / name
            stub.write_text(f'#!{sys.executable}\n' + '''
import json, os, sys
from pathlib import Path
name = Path(sys.argv[0]).name
args = sys.argv[1:]
with open(os.environ['LOG'], 'a') as log:
    print(json.dumps([name, *args]), file=log)
if name == 'docket' and args[:2] == ['doc', 'path']:
    kind, ticket = args[2:4]
    print(Path.cwd() / 'builds' / ticket / f'{kind}.md')
elif name == 'docket' and args == ['doc', 'show', 'loop', 'demo-1', '--json']:
    text = (Path.cwd() / 'builds' / 'demo-1' / 'loop.md').read_text()
    for field in ('Model', 'Coordinator', 'Terminal', 'Previous terminal'):
        if sum(1 for line in text.splitlines() if line.startswith(f'- {field}: ')) > 1:
            print(f'error: duplicate or empty {field}', file=sys.stderr)
            sys.exit(2)
    data = json.loads(os.environ['LOOP_JSON'])
    for line in text.splitlines():
        if line.startswith('- Terminal: '):
            data['terminal'] = line.split(': ', 1)[1]
        elif line.startswith('- Previous terminal: '):
            data['previous_terminal'] = line.split(': ', 1)[1]
    print(json.dumps(data))
elif name == 'pi' and args[:1] == ['--list-models']:
    print(os.getenv(
        'PI_MODELS',
        'provider model context max-out thinking images\\n'
        'openai-codex gpt-6.3-astra 272K 128K yes yes\\n'
        'openai-codex gpt-6.1-sol 500K 128K yes yes\\n'
        'anthropic claude-opus-5-5 1.0M 128K yes yes\\n',
    ))
elif name == 'agy' and args == ['models']:
    print(os.getenv(
        'AGY_MODELS',
        'gemini-4-neon-medium          Gemini 4 Neon (Medium)\\n'
        'gemini-4-neon-low             Gemini 4 Neon (Low)\\n',
    ))
elif name == 'hc' and args[:1] == ['get'] and args[-1:] == ['--json']:
    addr = args[1]
    terminals = json.loads(os.getenv(
        'HC_TERMINALS',
        json.dumps({
            't88': {'address': 't88', 'state': 'live'},
            't99': {'address': 't99', 'state': 'live'},
            'dead': {'address': 'dead', 'state': 'finished'},
            'alias': {'address': 't88', 'state': 'live'},
        }),
    ))
    if addr not in terminals:
        print(f'not found: {addr}', file=sys.stderr)
        sys.exit(1)
    print(json.dumps(terminals[addr]))
else:
    print(f'unexpected call: {name} {args}', file=sys.stderr)
    sys.exit(3)
''')
            stub.chmod(0o755)
        self.env['LOOP_JSON'] = json.dumps(BASE_DATA)

    def cli(self, *args, code=0, cwd=None, env=None):
        run_env = self.env if env is None else {**self.env, **env}
        result = subprocess.run(
            [sys.executable, SCRIPT, *args],
            env=run_env,
            cwd=cwd or self.repo,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout.strip() if not code else result.stderr

    def read_with_stub(self):
        with patch.object(loop_record, 'query', return_value=dict(BASE_DATA)):
            return loop_record.read('demo-1', self.loop.read_text())

    def test_model_switch_twice_keeps_one_model_line_and_reads_latest(self):
        self.cli('update', 'demo-1', '--model', 'anthropic/claude-opus-5-5')
        self.cli('update', 'demo-1', '--model', 'openai-codex/gpt-6.1-sol')
        text = self.loop.read_text()
        self.assertTrue(text.startswith(BASE_LOOP))
        self.assertEqual(sum(1 for line in text.splitlines() if line.startswith('- Model: ')), 1)
        self.assertEqual(
            text[len(BASE_LOOP):],
            '- Switch model: anthropic/claude-opus-5-5\n- Switch model: openai-codex/gpt-6.1-sol\n',
        )
        self.assertEqual(self.read_with_stub()['Model'], 'openai-codex/gpt-6.1-sol')

    def test_coordinator_change_keeps_one_coordinator_line_and_reads_latest(self):
        self.cli('update', 'demo-1', '--coordinator', 't88')
        self.cli('update', 'demo-1', '--coordinator', 't99')
        text = self.loop.read_text()
        self.assertTrue(text.startswith(BASE_LOOP))
        self.assertEqual(sum(1 for line in text.splitlines() if line.startswith('- Coordinator: ')), 1)
        self.assertEqual(
            text[len(BASE_LOOP):],
            '- Switch coordinator: t88\n- Switch coordinator: t99\n',
        )
        self.assertEqual(self.read_with_stub()['Coordinator'], 't99')

    def test_recovery_and_combined_update_preserves_existing_lines(self):
        self.loop.write_text(BASE_LOOP.rstrip('\n'))
        self.cli(
            'update', 'demo-1',
            '--model', 'anthropic/claude-opus-5-5',
            '--coordinator', 't88',
            '--recovery', 're-attached after restart',
        )
        text = self.loop.read_text()
        self.assertTrue(text.startswith(BASE_LOOP))
        self.assertEqual(
            text[len(BASE_LOOP):],
            '- Switch model: anthropic/claude-opus-5-5\n'
            '- Switch coordinator: t88\n'
            '- Recovery: re-attached after restart\n',
        )
        parsed = self.read_with_stub()
        self.assertEqual(parsed['Model'], 'anthropic/claude-opus-5-5')
        self.assertEqual(parsed['Coordinator'], 't88')

    def test_harness_and_agy_model_switch(self):
        self.cli('update', 'demo-1', '--model', 'agy:gemini-4-neon-medium')
        text = self.loop.read_text()
        self.assertIn('- Switch harness: agy\n- Switch model: gemini-4-neon-medium\n', text)
        parsed = self.read_with_stub()
        self.assertEqual(parsed['Harness'], 'agy')
        self.assertEqual(parsed['Model'], 'gemini-4-neon-medium')

        self.cli('update', 'demo-1', '--model', 'anthropic/claude-opus-5-5')
        text = self.loop.read_text()
        self.assertIn('- Switch harness: pi\n- Switch model: anthropic/claude-opus-5-5\n', text)
        parsed = self.read_with_stub()
        self.assertEqual(parsed['Harness'], 'pi')
        self.assertEqual(parsed['Model'], 'anthropic/claude-opus-5-5')

        err = self.cli('update', 'demo-1', '--model', 'agy:missing-model', code=2)
        self.assertIn('does not list', err)

    def test_combined_with_fallback_model_line(self):
        self.loop.write_text(BASE_LOOP + '- Fallback model: anthropic/claude-opus-5-5\n')
        self.assertEqual(self.read_with_stub()['Model'], 'anthropic/claude-opus-5-5')
        self.cli('update', 'demo-1', '--model', 'openai-codex/gpt-6.1-sol')
        self.assertEqual(self.read_with_stub()['Model'], 'openai-codex/gpt-6.1-sol')

    def test_validation_rejects_bad_inputs_without_editing(self):
        cases = [
            (['update', 'demo-1'], 'specify at least one'),
            (['update', 'demo-1', '--model', 'gpt-6.3-astra'], 'provider/model'),
            (['update', 'demo-1', '--model', 'provider/model'], 'does not list'),
            (['update', 'demo-1', '--model', 'openai-codex/missing-model'], 'does not list'),
            (['update', 'demo-1', '--coordinator', 'dead'], 'live'),
            (['update', 'demo-1', '--coordinator', 'missing'], 'live'),
            (['update', 'demo-1', '--coordinator', 'alias'], 'address'),
            (['update', 'demo-1', '--coordinator=-bad'], 'address'),
            (['update', 'demo-1', '--recovery', '   '], 'non-empty'),
            (['update', 'demo-1', '--recovery', 'line1\nline2'], 'single-line'),
        ]
        for args, expected in cases:
            with self.subTest(args=args):
                err = self.cli(*args, code=2)
                self.assertIn(expected, err)
                self.assertEqual(self.loop.read_text(), BASE_LOOP)

    def test_respects_loop_record_lock(self):
        with self.loop.open('r+') as locked:
            fcntl.flock(locked, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.cli('update', 'demo-1', '--recovery', 'should wait or fail', code=2)
        self.assertEqual(self.loop.read_text(), BASE_LOOP)

    def test_refuses_worktree_outside_main_checkout(self):
        worktree = self.root / 'wt'
        subprocess.run(
            ['git', '-C', str(self.repo), 'worktree', 'add', '-q', '-b', 'side', str(worktree)],
            check=True,
        )
        err = self.cli('update', 'demo-1', '--recovery', 'note', code=2, cwd=worktree)
        self.assertIn('main checkout', err)
        self.assertEqual(self.loop.read_text(), BASE_LOOP)

    def test_isolated_mode_help_through_symlink(self):
        link = self.root / 'linked-scripts'
        link.symlink_to(Path(SCRIPT).parent, target_is_directory=True)
        result = subprocess.run(
            [sys.executable, '-I', str(link / 'loop_record.py'), '--help'],
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn('ModuleNotFoundError', result.stderr)

    @unittest.skipUnless(shutil.which('docket'), 'real docket binary required')
    def test_real_docket_doc_show_accepts_updated_loop(self):
        (self.repo / 'docket.toml').write_text('prefix = "demo"\n')
        (self.repo / 'tickets').mkdir()
        real_docket = shutil.which('docket')
        (self.root / 'docket').unlink()
        (self.root / 'docket').symlink_to(real_docket)
        self.loop.write_text(BASE_LOOP + '- Fallback model: anthropic/claude-opus-5-5\n')
        self.cli('update', 'demo-1', '--model', 'openai-codex/gpt-6.1-sol', '--coordinator', 't88')
        self.cli('update', 'demo-1', '--model', 'anthropic/claude-opus-5-5', '--recovery', 'switched back')
        proc = subprocess.run(
            [real_docket, 'doc', 'show', 'loop', 'demo-1', '--json'],
            cwd=self.repo,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        old_cwd = Path.cwd()
        os.chdir(self.repo)
        try:
            parsed = loop_record.read('demo-1', self.loop.read_text())
        finally:
            os.chdir(old_cwd)
        self.assertEqual(parsed['Model'], 'anthropic/claude-opus-5-5')
        self.assertEqual(parsed['Coordinator'], 't88')

    def test_terminal_update_records_previous_and_current_terminal(self):
        terminals = {
            't88': {'address': 't88', 'state': 'live', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'demo-1'}},
            't99': {'address': 't99', 'state': 'live', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'demo-1'}},
        }
        env = {'HC_TERMINALS': json.dumps(terminals)}
        self.cli('update', 'demo-1', '--terminal', 't88', env=env)
        text = self.loop.read_text()
        self.assertEqual(sum(1 for line in text.splitlines() if line.startswith('- Terminal: ')), 1)
        self.assertEqual(sum(1 for line in text.splitlines() if line.startswith('- Previous terminal: ')), 1)
        self.assertIn('- Previous terminal: t2\n- Terminal: t88\n', text)
        self.assertEqual(loop_record.fields(text)['Terminal'], 't88')
        self.assertEqual(loop_record.fields(text)['Previous terminal'], 't2')

        self.cli('update', 'demo-1', '--terminal', 't99', env=env)
        text = self.loop.read_text()
        self.assertEqual(sum(1 for line in text.splitlines() if line.startswith('- Terminal: ')), 1)
        self.assertEqual(sum(1 for line in text.splitlines() if line.startswith('- Previous terminal: ')), 1)
        self.assertIn('- Previous terminal: t88\n- Terminal: t99\n', text)
        self.assertEqual(loop_record.fields(text)['Terminal'], 't99')
        self.assertEqual(loop_record.fields(text)['Previous terminal'], 't88')

    def test_terminal_update_rejects_wrong_label_cwd_or_state(self):
        terminals = {
            't80': {'address': 't80', 'state': 'finished', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'demo-1'}},
            't81': {'address': 't81', 'state': 'live', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'other-1'}},
            't82': {'address': 't82', 'state': 'live', 'cwd': '/tmp/other-build',
                    'labels': {'ticket': 'demo-1'}},
            't83': {'address': 't83', 'state': 'live', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'demo-1', 'role': 'issue-chat'}},
            't84': {'address': 't84', 'state': 'live', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'demo-1', 'scratch': '1'}},
        }
        env = {'HC_TERMINALS': json.dumps(terminals)}
        for addr, expected in [
            ('t80', 'live'),
            ('t81', 'ticket'),
            ('t82', 'worktree'),
            ('t83', 'issue-chat'),
            ('t84', 'scratch'),
            ('bad-id', 'address'),
        ]:
            with self.subTest(addr=addr):
                err = self.cli('update', 'demo-1', '--terminal', addr, code=2, env=env)
                self.assertIn(expected, err)
                self.assertEqual(self.loop.read_text(), BASE_LOOP)

    @unittest.skipUnless(shutil.which('docket'), 'real docket binary required')
    def test_real_docket_doc_show_accepts_updated_terminal(self):
        (self.repo / 'docket.toml').write_text('prefix = "demo"\n')
        (self.repo / 'tickets').mkdir()
        real_docket = shutil.which('docket')
        (self.root / 'docket').unlink()
        (self.root / 'docket').symlink_to(real_docket)
        terminals = {
            't88': {'address': 't88', 'state': 'live', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'demo-1'}},
            't99': {'address': 't99', 'state': 'live', 'cwd': '/tmp/demo-build',
                    'labels': {'ticket': 'demo-1'}},
        }
        env = {'HC_TERMINALS': json.dumps(terminals)}
        self.cli('update', 'demo-1', '--terminal', 't88', env=env)
        self.cli('update', 'demo-1', '--terminal', 't99', env=env)
        proc = subprocess.run(
            [real_docket, 'doc', 'show', 'loop', 'demo-1', '--json'],
            cwd=self.repo,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data['previous_terminal'], 't88')
        self.assertEqual(data['terminal'], 't99')

    def test_harness_and_agy_model_switch(self):
        self.cli('update', 'demo-1', '--model', 'agy:gemini-4-neon-medium')
        text = self.loop.read_text()
        self.assertIn('- Switch harness: agy\n- Switch model: gemini-4-neon-medium\n', text)
        parsed = self.read_with_stub()
        self.assertEqual(parsed['Harness'], 'agy')
        self.assertEqual(parsed['Model'], 'gemini-4-neon-medium')

        self.cli('update', 'demo-1', '--model', 'anthropic/claude-opus-5-5')
        text = self.loop.read_text()
        self.assertIn('- Switch harness: pi\n- Switch model: anthropic/claude-opus-5-5\n', text)
        parsed = self.read_with_stub()
        self.assertEqual(parsed['Harness'], 'pi')
        self.assertEqual(parsed['Model'], 'anthropic/claude-opus-5-5')

        err = self.cli('update', 'demo-1', '--model', 'agy:missing-model', code=2)
        self.assertIn('does not list', err)
