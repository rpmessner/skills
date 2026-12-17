import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name('ask.py')
QUESTION = ('question', 'x-1', '--kind', 'confirm', '--title', 'Ready', '--ask', 'Ready?')
FAKE = '''
import json, os, sys
from pathlib import Path
root = Path(os.environ['HOME'])
args = sys.argv[1:]
questions = root/'questions'
def opt(flag):
    for i, arg in enumerate(args):
        if arg == flag and i + 1 < len(args):
            return args[i + 1]
        if arg.startswith(flag + '='):
            return arg.split('=', 1)[1]
    return None
if args == ['question', 'ls', '--json']:
    print(questions.read_text() if questions.exists() else '[]')
elif args == ['step', 'list', '--json']:
    print(os.getenv('STEPS', '[]'))
elif args == ['stalled', '--json']:
    print(os.getenv('STALLED', '{"tickets":[],"skipped":[]}'))
elif args == ['hold', '--list', '--json']:
    print(os.getenv('HOLDS', '{}'))
elif args[:2] == ['step', 'create']:
    (root/'writes').write_text(json.dumps(args))
    print('{"id":"x-s-1"}')
elif args[:2] == ['question', 'new']:
    with (root/'writes').open('a') as out:
        print(json.dumps(args), file=out)
    record = dict(ticket=opt('--ticket'), status='open', id='x-q-1',
                  kind=opt('--kind'), title=opt('--title'), ask=opt('--ask'))
    if os.getenv('SLOW'):
        import time
        time.sleep(0.3)
    questions.write_text(json.dumps([record]))
    print(json.dumps(record))
    if os.getenv('UNCERTAIN'): sys.exit(1)
else:
    sys.exit(str(args))
'''


class AskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = dict(os.environ, HOME=tmp.name, XDG_CONFIG_HOME=tmp.name, XDG_DATA_HOME=tmp.name,
                        PATH=tmp.name + os.pathsep + os.environ['PATH'])
        subprocess.run(['git', 'init', '-q'], cwd=self.root, env=self.env, check=True)
        docket = self.root/'docket'
        docket.write_text(f'#!{sys.executable}\n' + FAKE)
        docket.chmod(0o755)
        self.writes = self.root/'writes'

    def cli(self, *args, success=True, code=None):
        result = subprocess.run([sys.executable, '-I', SCRIPT, *args], cwd=self.root, env=self.env,
                                text=True, capture_output=True, timeout=10)
        if code is not None:
            self.assertEqual(result.returncode, code, result.stderr)
            return result.stdout.strip() if code == 0 else result.stderr
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout.strip() if success else result.stderr

    def test_concurrent_filers_share_one_ask_across_worktrees(self):
        other = self.root/'other'
        for args in (('-c', 'user.name=Test', '-c', 'user.email=test@example.org',
                      'commit', '--allow-empty', '-qm', 'base'),
                     ('worktree', 'add', '-q', '--detach', other)):
            subprocess.run(['git', *args], cwd=self.root, env=self.env, check=True)
        self.env['SLOW'] = '1'
        processes = [subprocess.Popen([sys.executable, '-I', SCRIPT, *QUESTION], cwd=cwd,
                                      env=self.env, text=True, stdout=subprocess.PIPE,
                                      stderr=subprocess.PIPE) for cwd in (self.root, other)]
        results = [p.communicate(timeout=10) for p in processes]
        self.assertEqual([p.returncode for p in processes], [0, 0], results)
        self.assertCountEqual([out.strip() for out, _ in results], ['filed x-q-1', 'reused x-q-1'])
        self.assertEqual(len(self.writes.read_text().splitlines()), 1)

    def test_step_blocks_question_only_for_its_ticket(self):
        self.env['STEPS'] = '[{"ticket":"x-1","state":"open","id":"x-s-2","instruction":"Try it"}]'
        err = self.cli(*QUESTION, code=2)
        self.assertIn('x-s-2', err)
        self.assertIn('docket step withdraw x-s-2', err)
        self.assertFalse(self.writes.exists())
        self.assertEqual(self.cli('step', 'x-2', 'Try it', '--then', 'Resume'), 'filed x-s-1')
        self.assertEqual(json.loads(self.writes.read_text()),
                         ['step', 'create', 'Try it', '--ticket', 'x-2', '--then', 'Resume', '--json'])

    def test_different_question_while_question_open_refuses(self):
        self.assertEqual(self.cli(*QUESTION), 'filed x-q-1')
        for variant in [
            ('question', 'x-1', '--kind', 'confirm', '--title', 'Other', '--ask', 'Ready?'),
            ('question', 'x-1', '--kind', 'confirm', '--title', 'Ready', '--ask', 'Ship now?'),
            ('question', 'x-1', '--kind', 'choice', '--title', 'Ready', '--ask', 'Ready?'),
        ]:
            with self.subTest(variant=variant):
                err = self.cli(*variant, code=2)
                self.assertIn('x-q-1', err)
                self.assertIn('docket question withdraw x-q-1', err)
                self.assertIn('one ask', err)
        self.assertEqual(len(self.writes.read_text().splitlines()), 1)

    def test_same_question_reuses_after_trimming_whitespace(self):
        self.assertEqual(self.cli(*QUESTION), 'filed x-q-1')
        self.assertEqual(self.cli(*QUESTION, code=0), 'reused x-q-1')
        self.assertEqual(
            self.cli('question', 'x-1', '--kind', ' confirm ', '--title= Ready ', '--ask', '  Ready?  ', code=0),
            'reused x-q-1',
        )
        self.assertEqual(len(self.writes.read_text().splitlines()), 1)

    def test_different_step_while_step_open_refuses_and_same_step_reuses(self):
        self.env['STEPS'] = '[{"ticket":"x-1","state":"open","id":"x-s-2","instruction":"Try it"}]'
        err = self.cli('step', 'x-1', 'Run backup', '--then', 'Resume', code=2)
        self.assertIn('x-s-2', err)
        self.assertIn('docket step withdraw x-s-2', err)
        self.assertIn('one ask', err)
        self.assertFalse(self.writes.exists())
        self.assertEqual(self.cli('step', 'x-1', '  Try it  ', '--then', 'Resume', code=0), 'reused x-s-2')
        self.assertFalse(self.writes.exists())

    def test_step_command_requires_machine_before_filing(self):
        step = ('step', 'x-1', 'Try demo', '--then', 'Resume')
        for args in [('--copy', 'demo'), ('--copy=demo', '--machine', ' '),
                     ('--action', 'Open', '--run=demo', '--expect', 'Green')]:
            with self.subTest(args=args):
                self.assertIn('--machine work_mac', self.cli(*step, *args, success=False))
                self.assertFalse(self.writes.exists())

    def test_step_forwards_command_and_machine(self):
        for args in [('--copy', 'demo', '--machine', 'ryanpc'),
                     ('--machine=work_mac', '--action', 'Open', '--run', 'demo', '--expect', 'Green')]:
            with self.subTest(args=args):
                self.assertEqual(self.cli('step', 'x-1', 'Try', '--then', 'Resume', *args), 'filed x-s-1')
                self.assertEqual(json.loads(self.writes.read_text()),
                                 ['step', 'create', 'Try', '--ticket', 'x-1', '--then', 'Resume', *args, '--json'])

    def test_pull_is_the_ask(self):
        row = dict(id='x-1', accounted=dict(kind='in_review', pull=42))
        self.env['STALLED'] = json.dumps(dict(tickets=[row], skipped=[]))
        out = self.cli(*QUESTION, code=0)
        self.assertTrue(out.startswith('reused 42'), out)
        self.assertIn('not filed', out)
        self.assertIn('pull request is the ask', out)
        self.assertFalse(self.writes.exists())
        self.env['HOLDS'] = '{"x-2":{"waits_on":"https://github.com/org/repo/pull/7"}}'
        out = self.cli('question', 'x-2', *QUESTION[2:], code=0)
        self.assertTrue(out.startswith('reused https://github.com/org/repo/pull/7'), out)
        self.assertIn('not filed', out)
        self.assertIn('pull request is the ask', out)
        self.assertFalse(self.writes.exists())

    def test_no_remote_files_one_question_despite_skipped_pull_read(self):
        self.env['STALLED'] = '{"tickets":[],"skipped":["Pull request read skipped."]}'
        self.assertEqual(self.cli(*QUESTION), 'filed x-q-1')
        self.assertEqual(self.cli(*QUESTION), 'reused x-q-1')
        self.assertEqual(json.loads(self.writes.read_text()),
                         ['question', 'new', '--ticket', 'x-1', *QUESTION[2:], '--json'])

    def test_non_github_remote_allows_step_but_github_upstream_blocks_it(self):
        self.env['STALLED'] = '{"tickets":[],"skipped":["Pull request read skipped."]}'
        step = ('step', 'x-1', 'Try', '--then', 'Resume')
        subprocess.run(['git', 'remote', 'add', 'origin', 'https://example.org/github.com/mirror'],
                       cwd=self.root, env=self.env, check=True)
        self.assertEqual(self.cli(*step), 'filed x-s-1')
        subprocess.run(['git', 'remote', 'add', 'upstream', 'git@github.com:org/repo.git'],
                       cwd=self.root, env=self.env, check=True)
        self.assertIn('skipped', self.cli(*step, success=False))

    def test_unknown_pull_or_step_state_refuses(self):
        subprocess.run(['git', 'remote', 'add', 'origin', 'https://github.com/org/repo.git'],
                       cwd=self.root, env=self.env, check=True)
        for skip in ('Pull request read skipped.', dict(id='x-1', reason='Pull request read skipped.')):
            self.env['STALLED'] = json.dumps(dict(tickets=[], skipped=[skip]))
            self.assertIn('skipped', self.cli(*QUESTION, success=False))
        del self.env['STALLED']
        self.env['STEPS'] = '{}'
        self.cli(*QUESTION, success=False)
        self.assertFalse(self.writes.exists())

    def test_ambiguous_records_never_report_success_or_file(self):
        for state, key in [('open', None), (None, 'x-s-1')]:
            self.env['STEPS'] = json.dumps([dict(ticket='x-1', state=state, id=key)])
            self.cli(*QUESTION, success=False)
        self.assertFalse(self.writes.exists())

    def test_cannot_override_checked_ticket(self):
        for override in [('--ticket', 'x-2'), ('--ticket=x-2',)]:
            self.cli(*QUESTION, *override, success=False)
        self.assertFalse(self.writes.exists())

    def test_lock_timeout_never_files(self):
        with (self.root/'.git/dispatch-ask.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.assertIn('lock', self.cli(*QUESTION, success=False))
        self.assertFalse(self.writes.exists())

    def test_uncertain_write_is_looked_up_before_retry(self):
        self.env['UNCERTAIN'] = '1'
        self.cli(*QUESTION, success=False)
        self.assertEqual(self.cli(*QUESTION), 'reused x-q-1')
        self.assertEqual(json.loads(self.writes.read_text()),
                         ['question', 'new', '--ticket', 'x-1', *QUESTION[2:], '--json'])
