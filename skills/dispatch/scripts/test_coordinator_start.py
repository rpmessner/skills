import json
import os
from pathlib import Path
import shutil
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
        self.docket = '{}'
        self.docket_fail = ''
        (self.root / 'git').symlink_to(shutil.which('git'))
        for name in ('hc', 'herdr-app', 'docket'):
            stub = self.root / name
            stub.write_text(f'#!{sys.executable}\n' + '''
import json, os, sys
from pathlib import Path
name = Path(sys.argv[0]).name
args = sys.argv[1:]
with open(os.environ['LOG'], 'a') as log:
    print(json.dumps([name, *args]), file=log)
if name == 'docket' and args == ['coordinator', '--json']:
    print(os.environ['DOCKET_REPLY'])
    if os.environ.get('DOCKET_FAIL'):
        sys.exit('docket unavailable')
elif name == 'hc' and args == ['ls', '--json']:
    print(os.environ['LIST'])
elif name == 'hc' and args == ['ls', '--label', 'role=coordinator', '--json']:
    if os.environ['LIST'] == 'error':
        sys.exit('hc unavailable')
    listing = json.loads(os.environ['LIST'])
    listing['terminals'] = [t for t in listing['terminals']
                            if not isinstance(t, dict) or t.get('role', 'coordinator') == 'coordinator']
    print(json.dumps(listing))
elif name == 'hc' and args[0] == 'run':
    print(json.dumps({'address': 't9', 'state': 'live'}))
elif name == 'herdr-app' and os.environ['APP'] == 'off':
    print('app unavailable', file=sys.stderr)
    sys.exit('connection refused')
elif name == 'herdr-app' and args == ['ls']:
    print(os.environ['LAYOUT'])
elif name == 'herdr-app' and args[:2] == ['do', 'agent.focus']:
    if os.environ['APP'] == 'reject':
        print(json.dumps({'error': 'focus refused'}, indent=2))
        sys.exit(1)
    print('{}')
else:
    sys.exit(2)
''')
            stub.chmod(0o755)

    def launch(self, *args, listing='{"terminals":[]}', app='on', caller=None):
        spaces = [
            {'id': 'sp1', 'name': 'demo', 'tabs': [{'terminals': [{'terminal': 't1'}]}]},
            {'id': 'sp2', 'name': 'other', 'tabs': [{'terminals': [{'terminal': 't2'}]}]},
            {'id': 'sp3', 'name': 'demo', 'tabs': [{'terminals': [{'terminal': 't3'}]}]},
        ]
        env = dict(os.environ, PATH=str(self.root), DOCKET_REPLY=self.docket,
                   DOCKET_FAIL=self.docket_fail,
                   LIST=listing, LOG=str(self.log), APP=app, LAYOUT=json.dumps({'spaces': spaces}))
        env.pop('HC_TERMINAL_ID', None)
        if caller:
            env['HC_TERMINAL_ID'] = caller
        self.log.write_text('')
        result = subprocess.run([sys.executable, SCRIPT, *args], cwd=self.repo,
                                env=env, capture_output=True, text=True)
        self.calls = [json.loads(line) for line in self.log.read_text().splitlines()]
        if '--expect' in args:
            self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))
        return result

    def test_expect_requires_focus(self):
        result = self.launch('--expect', 't4', self.repo)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertIn('--expect requires --focus', result.stderr)
        self.assertEqual(self.calls, [])

    def expect(self, rows, app='on'):
        return self.launch('--focus', '--expect', 't4', self.repo,
                           listing=json.dumps({'terminals': rows}), app=app)

    def test_expect_focuses_docket_coordinator_outside_repo(self):
        row = {'state': 'live', 'address': 't4', 'cwd': str(self.root), 'role': None}
        for source in ('global', 'agent', 'config', 'label'):
            with self.subTest(source=source):
                self.docket = json.dumps({str(self.repo): {'source': source, 'address': 't4'}})
                result = self.expect([row])
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, 'demo: focused t4\n')
                self.assertEqual(result.stderr, '')
                self.assertIn(['herdr-app', 'do', 'agent.focus', '--terminal', 't4'], self.calls)

    def assert_refused(self, rows):
        result = self.expect(rows)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, '')
        self.assertEqual(result.stderr, 'coordinator-start: t4 is not a live coordinator for demo\n')
        self.assertFalse(any('agent.focus' in c for c in self.calls))

    def test_expect_docket_match_requires_live_address(self):
        self.docket = json.dumps({str(self.repo): {'source': 'global', 'address': 't4'}})
        row = {'address': 't4', 'cwd': str(self.root), 'role': None, 'state': 'finished'}
        self.assert_refused([row])
        self.assert_refused([dict(row, address='t5', state='live')])

    def test_expect_docket_match_is_specific_to_repo_and_address(self):
        other = {'state': 'live', 'address': 't4', 'cwd': str(self.root)}
        mapping = {str(self.root): {'source': 'label', 'address': 't4'}}
        self.docket = json.dumps(mapping)
        self.assert_refused([other])
        mapping[str(self.repo)] = {'source': 'global', 'address': 't5'}
        self.docket = json.dumps(mapping)
        self.assert_refused([dict(other, role=None)])
        result = self.expect([dict(other, cwd=str(self.repo))])
        self.assertEqual(result.stdout, 'demo: focused t4\n')

    def test_expect_unavailable_docket_keeps_label_and_cwd_rule(self):
        row = {'state': 'live', 'address': 't4', 'cwd': str(self.repo)}
        for case in ('junk', '[]', 'failure', 'missing'):
            with self.subTest(case=case):
                self.docket = case
                if case == 'failure':
                    self.docket = json.dumps({str(self.repo): {'source': 'global', 'address': 't4'}})
                    self.docket_fail = '1'
                if case == 'missing':
                    (self.root / 'docket').unlink()
                result = self.expect([row])
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, 'demo: focused t4\n')
                self.assertEqual(result.stderr, '')
                self.assert_refused([dict(row, role=None)])
                self.assert_refused([dict(row, cwd=str(self.root))])

    def test_expect_focuses_exact_address_even_if_listed_second(self):
        row = {'state': 'live', 'cwd': str(self.repo)}
        result = self.expect([dict(row, address='t5'), dict(row, address='t4')])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, 'demo: focused t4\n')
        self.assertEqual(result.stderr, '')
        self.assertEqual([c for c in self.calls if 'agent.focus' in c],
                         [['herdr-app', 'do', 'agent.focus', '--terminal', 't4']])

    def test_expect_refuses_anything_but_the_live_repo_coordinator(self):
        target = {'state': 'live', 'address': 't4', 'cwd': str(self.repo)}
        for case, rows in {
            'gone': [],
            'replacement': [dict(target, address='t5')],
            'finished': [dict(target, state='finished')],
            'wrong repo': [dict(target, cwd=str(self.root))],
            'wrong role': [dict(target, role='builder')],
        }.items():
            with self.subTest(case=case):
                result = self.expect(rows)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, '')
                self.assertRegex(result.stderr, r'^coordinator-start: .*t4.*\n$')
                self.assertFalse(any('agent.focus' in c for c in self.calls))

    def test_expect_reports_app_failure_without_claiming_focus(self):
        row = {'state': 'live', 'address': 't4', 'cwd': str(self.repo)}
        for app, reason in [('off', 'app unavailable'), ('reject', 'focus refused')]:
            with self.subTest(app=app):
                result = self.expect([row], app=app)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, '')
                self.assertEqual(len(result.stderr.splitlines()), 1)
                self.assertIn(reason, result.stderr)

    def test_expect_reports_one_line_if_core_lookup_fails(self):
        for listing in ('error', '{"terminals":[null]}'):
            with self.subTest(listing=listing):
                result = self.launch('--focus', '--expect', 't4', self.repo, listing=listing)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, '')
                self.assertEqual(len(result.stderr.splitlines()), 1)
                self.assertFalse(any('agent.focus' in c for c in self.calls))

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
        self.assertEqual(result.stdout, 'demo: started at t9\n')
        self.assertEqual(result.stderr, '')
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

    def test_join_callers_matching_space_in_a_new_tab(self):
        result = self.launch('--focus', caller='t3')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, 'demo: started at t9\n')
        self.assertEqual(result.stderr, '')
        run, = [c for c in self.calls if c[:2] == ['hc', 'run']]
        self.assertEqual([arg for arg in run if arg.startswith('herdr.')], ['herdr.space=sp3'])
        self.assertIn(['herdr-app', 'do', 'agent.focus', '--terminal', 't9'], self.calls)

    def test_different_caller_space_keeps_repo_label(self):
        result = self.launch(caller='t2')
        self.assertEqual(result.returncode, 0, result.stderr)
        run, = [c for c in self.calls if c[:2] == ['hc', 'run']]
        self.assertIn('herdr.space=demo', run)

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
        result = self.launch(listing=json.dumps({'terminals': [row]}), caller='t3')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, 'demo: already running at t4\n')
        self.assertEqual(result.stderr, '')
        self.assertIn(['herdr-app', 'do', 'agent.focus', '--terminal', 't4'], self.calls)
        self.assertFalse(any(call[:2] == ['hc', 'run'] for call in self.calls))
