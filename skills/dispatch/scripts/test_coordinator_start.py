import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name('coordinator-start')


class CoordinatorStartTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / 'demo'
        subprocess.run(['git', 'init', '-q', self.repo], check=True)
        self.log = self.root / 'calls'
        self.log.touch()
        for name in ('hc', 'herdr-app'):
            stub = self.root / name
            stub.write_text(f'#!{sys.executable}\n' + '''
import json, os, sys
from pathlib import Path
name = Path(sys.argv[0]).name
args = sys.argv[1:]
with open(os.environ['LOG'], 'a') as log:
    print(json.dumps([name, *args]), file=log)
if name == 'hc' and args == ['ls', '--label', 'role=coordinator', '--json']:
    if os.environ['LIST'] == 'error':
        sys.exit(1)
    print(os.environ['LIST'])
elif name == 'hc' and args[0] == 'run':
    print(json.dumps({'address': 't9', 'state': 'live'}))
elif name == 'herdr-app' and os.environ['APP'] == 'off':
    sys.exit(1)
elif name == 'herdr-app' and args == ['ls']:
    print('{"spaces":[]}')
elif name == 'herdr-app' and args[:2] == ['do', 'agent.focus']:
    print('{}')
else:
    sys.exit(2)
''')
            stub.chmod(0o755)

    def launch(self, *args, listing='{"terminals":[]}', app='on'):
        env = dict(os.environ, PATH=f'{self.root}:{os.environ["PATH"]}',
                   LIST=listing, LOG=str(self.log), APP=app)
        result = subprocess.run([sys.executable, SCRIPT, *args], cwd=self.repo,
                                env=env, capture_output=True, text=True)
        self.calls = [json.loads(line) for line in self.log.read_text().splitlines()]
        return result

    def test_unreadable_core_never_means_empty(self):
        result = self.launch(listing='error')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(len(self.calls), 1)

    def test_incomplete_listing_is_not_empty(self):
        result = self.launch(listing='{"terminals":[{"state":"live","cwd":"","address":"t5"}]}')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(len(self.calls), 1)

    def test_closed_window_on_reuse_still_names_the_terminal(self):
        row = {'state': 'live', 'cwd': str(self.repo), 'address': 't4'}
        result = self.launch(listing=json.dumps({'terminals': [row]}), app='off')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('herdr-app unavailable', result.stderr)
        self.assertIn('t4', result.stdout)
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_closed_window_keeps_background_launch_and_reports_it(self):
        result = self.launch(app='off')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('herdr-app unavailable', result.stderr)
        self.assertIn('t9', result.stdout)

    def test_launch_is_named_labelled_and_interactive_without_focus(self):
        result = self.launch()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('t9', result.stdout)
        launches = [c for c in self.calls if c[:2] == ['hc', 'run']]
        self.assertEqual(len(launches), 1)
        args = launches[0]
        self.assertEqual(args[:args.index('--')], [
            'hc', 'run', '--bg', '--outlive-parent', '--json', '--name', 'demo',
            '--cwd', str(self.repo), '--label', 'role=coordinator', '--label', 'herdr.space=demo'])
        command, prompt = args[args.index('--') + 1:]
        self.assertEqual(command, 'claude')
        self.assertRegex(prompt, r'orient.*dispatch.*ready --go --json.*report')
        self.assertFalse(any('agent.focus' in c for c in self.calls))

    def test_worktree_coordinator_does_not_own_main_checkout(self):
        linked = self.root / 'linked'
        subprocess.run(['git', '-C', self.repo, 'worktree', 'add', '--orphan', '-q',
                        '-b', 'other', linked], check=True)
        row = {'state': 'live', 'cwd': str(linked), 'address': 't4'}
        result = self.launch(linked, '--focus', listing=json.dumps({'terminals': [row]}))
        self.assertEqual(result.returncode, 0, result.stderr)
        run, = [c for c in self.calls if c[:2] == ['hc', 'run']]
        self.assertEqual(run[run.index('--cwd') + 1], str(self.repo))
        self.assertIn(['herdr-app', 'do', 'agent.focus', '--terminal', 't9'], self.calls)

    def test_reuse_resolves_launch_folder(self):
        alias = self.root / 'alias'
        alias.symlink_to(self.repo)
        row = {'state': 'live', 'cwd': str(alias), 'address': 't4'}
        result = self.launch(listing=json.dumps({'terminals': [row]}))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('t4', result.stdout)
        self.assertIn(['herdr-app', 'do', 'agent.focus', '--terminal', 't4'], self.calls)
        self.assertFalse(any(call[:2] == ['hc', 'run'] for call in self.calls))
