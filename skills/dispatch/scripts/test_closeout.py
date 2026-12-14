import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name('closeout.py').resolve()
URL = 'https://github.com/test/demo/pull/1'
FOOTER = '🤖 Generated with [Claude Code](https://claude.com/claude-code)'
PUBLISH = ('publish', 'x-1', '--title', 'Demo')
RETIRE = ('retire', 'x-1', '--close', 'verified')
RECORDS = ('records', '--ticket', 'x-1', '--title', 'Records')

FAKE = '''
import json, os, sys
from pathlib import Path
root = Path.home()
tool = Path(sys.argv[0]).name
args = sys.argv[1:]
with (root/'calls').open('a') as f:
    print(tool, *args, file=f)
if tool == 'gh':
    if args[:2] == ['pr','list']:
        print(os.getenv('PRS','[]'))
    elif args[:2] == ['pr','create']:
        (root/'body').write_bytes(Path(args[args.index('--body-file')+1]).read_bytes())
        print(os.environ['URL'])
    elif args[:2] == ['pr','view']:
        print(json.dumps(dict(url=os.environ['URL'],state=os.getenv('STATE','MERGED'),
                              headRefName='feat/demo',baseRefName='main')))
    else: sys.exit(95)
elif tool == 'docket':
    if args == ['question','ls','--json']: print(os.environ['ANSWERS'])
    elif args[:2] == ['doc', 'path']: print(Path.cwd()/'builds'/args[3]/(args[2]+'.md'))
    elif args[0] == 'show': print(json.dumps(dict(status=(root/'status').read_text())))
    elif args[0] == 'close': (root/'status').write_text('closed')
    elif args[0] == 'update': (root/'status').write_text(args[-1])
    elif args[:2] == ['hold','--list']: print('{}')
    elif args[0] not in ('hold','check'): sys.exit(96)
elif tool == 'devserve':
    if os.getenv('FAIL_PREVIEW'): sys.exit(97)
    print('{"previews":[]}')
elif tool == 'hc':
    path = root/'terms'
    terms = json.loads(path.read_text())
    if args[0] == 'ls':
        assert '--all' in args or ('--label' in args and not terms)
        print(json.dumps(dict(terminals=terms)))
    elif args[0] == 'get': print(json.dumps(next(t for t in terms if t['address']==args[1])))
    else:
        t = next(t for t in terms if t['address']==args[1])
        if args[0] == 'kill': t['state']='finished'
        elif args[0] == 'rm' and t['state']=='finished': terms.remove(t)
        else: sys.exit(98)
        path.write_text(json.dumps(terms))
'''


class CloseoutTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / 'demo'
        self.tree = self.root / 'build'
        self.remote = self.root / 'origin.git'
        self.answer = dict(kind='confirm', pull=URL, status='answered', answer='accept')
        self.env = dict(os.environ, HOME=str(self.root), XDG_CONFIG_HOME=str(self.root),
                        GIT_CONFIG_NOSYSTEM='1', PATH=f'{self.root}:/usr/bin:/bin',
                        URL=URL, ANSWERS=json.dumps([self.answer]))
        for name in ('docket', 'hc', 'devserve', 'gh'):
            exe = self.root / name
            exe.write_text(f'#!{sys.executable}\n' + FAKE)
            exe.chmod(0o755)
        self.config = self.root / 'docket-config/docket/config.toml'
        self.config.parent.mkdir(parents=True)
        self.env['XDG_CONFIG_HOME'] = str(self.config.parent.parent)
        self.config.write_text("repos = ['~/demo']\n")
        self.calls = self.root / 'calls'
        self.calls.touch()
        self.status = self.root / 'status'
        self.status.write_text('in_progress')
        self.terms = self.root / 'terms'
        self.terminals = [dict(address='t1', name='build', state='live', cwd=str(self.tree),
                               labels={'ticket': 'x-1'}),
                          dict(address='t2', parent='t1', state='finished')]
        self.terms.write_text(json.dumps(self.terminals))
        self.git(self.root, 'init', '-qb', 'main', '--bare', self.remote)
        self.git(self.root, 'init', '-qb', 'main', self.repo)
        self.git(self.repo, 'config', 'user.name', 'test')
        self.git(self.repo, 'config', 'user.email', 'test@example.org')
        self.git(self.repo, 'remote', 'add', 'origin', self.remote)
        (self.repo/'code').write_text('old')
        self.git(self.repo, 'add', '.')
        self.git(self.repo, 'commit', '-qm', 'start')
        self.git(self.repo, 'push', '-q', 'origin', 'main')
        self.git(self.repo, 'worktree', 'add', '-qb', 'feat/demo', self.tree)
        self.docs = self.repo / 'builds/x-1'
        self.docs.mkdir(parents=True)
        self.report = self.docs / 'report.md'
        self.report.write_text('tested')
        self.body = self.docs / 'pr.md'
        self.body.write_text(f'## Summary\nDemo\n## Evidence\nTests\n## Merge Danger\nLow\n{FOOTER}\n')
        (self.docs/'loop.md').write_text(f'''# Loop: x-1
- Ticket: x-1
- Build name: build
- Branch: feat/demo
- Worktree: {self.tree}
- Terminal: t1 (launched today)
- Report: {self.report}
''')

    def git(self, cwd, *args):
        return subprocess.check_output(['git', *args], cwd=cwd, env=self.env, text=True).strip()

    def cli(self, *args, code=0):
        p = subprocess.run([sys.executable, SCRIPT, *args], cwd=self.repo, env=self.env,
                           text=True, capture_output=True)
        output = p.stdout + p.stderr
        self.assertEqual(p.returncode, code, output)
        if code == 2:
            self.assertIn('refused', output.lower())
            self.assertNotIn('hc kill', self.calls.read_text())
            self.assertEqual(self.status.read_text(), 'in_progress')
        return output

    def publish(self, code=0):
        return self.cli(*PUBLISH, '--gate', 'test -f builds/x-1/report.md', code=code)

    def test_publish(self):
        (self.tree/'.pi').mkdir()
        (self.tree/'.pi/log').touch()
        (self.repo/'code').write_text('new')
        self.git(self.repo, 'commit', '-qam', 'update')
        self.git(self.repo, 'push', '-q', 'origin', 'main')
        self.assertIn(URL, self.publish())
        self.assertEqual(self.git(self.remote, 'ls-tree', '-r', '--name-only', 'feat/demo').splitlines(),
                         ['builds/x-1/pr.md', 'builds/x-1/report.md', 'code'])
        self.assertEqual(self.git(self.remote, 'show', 'feat/demo:code'), 'new')
        self.assertIn('Co-Authored-By:', self.git(self.remote, 'log', '-1', '--format=%B', 'feat/demo'))
        self.assertEqual(self.calls.read_text().count('gh pr create'), 1)
        self.assertEqual((self.root/'body').read_bytes(), self.body.read_bytes())
        self.assertTrue((self.tree/'.pi/log').exists())
        self.assertNotIn('docket', self.calls.read_text())

    def test_existing_pr(self):
        self.env['PRS'] = json.dumps([dict(url=URL, baseRefName='main')])
        self.assertIn(URL, self.publish())
        self.assertNotIn('create', self.calls.read_text())

    def test_launch_to_closeout(self):
        loop = self.docs / 'loop.md'
        loop.unlink()
        self.report.unlink()
        self.terms.write_text('[]')
        subprocess.run([sys.executable, SCRIPT.with_name('launch.py'), 'prepare', 'x-1',
                        '--name', 'build', '--worktree', self.tree, '--branch', 'feat/demo',
                        '--also', 'x-2'], cwd=self.repo, env=dict(self.env, HC_TERMINAL_ID='t9'),
                       capture_output=True, check=True)
        self.report.write_text('tested')
        self.assertIn('missing Terminal in loop.md', self.publish(2))
        self.terms.write_text(json.dumps(self.terminals))
        with loop.open('a') as record:
            record.write('- Terminal: t1\n')
        self.assertIn(URL, self.publish())
        self.git(self.tree, 'push', '-q', 'origin', 'HEAD:main')
        self.cli(*RETIRE)
        self.assertEqual(self.status.read_text(), 'closed')

    def test_missing_loop_fields(self):
        loop = self.docs / 'loop.md'
        lines = loop.read_text().replace('Ticket:', 'Tickets:').splitlines(True)
        for field in ('Tickets', 'Build name', 'Terminal', 'Worktree', 'Branch', 'Report'):
            with self.subTest(field=field):
                loop.write_text(''.join(line for line in lines if not line.startswith(f'- {field}:')))
                self.assertIn(f'missing {field} in loop.md', self.cli(*RETIRE, code=2))

    def test_secondary_ticket_cannot_publish(self):
        loop = self.docs / 'loop.md'
        loop.write_text(loop.read_text().replace('Ticket: x-1', 'Tickets: x-2 x-1'))
        self.assertIn('wrong ticket in loop.md', self.publish(2))

    def test_missing_loop(self):
        (self.docs / 'loop.md').unlink()
        for args in (RETIRE, (*PUBLISH, '--gate', 'true')):
            with self.subTest(command=args[0]):
                output = self.cli(*args, code=2)
                self.assertIn('no build recorded for x-1: nothing to publish or retire', output)
                self.assertNotIn('[Errno', output)

    def test_missing_report(self):
        self.report.unlink()
        self.assertIn('report', self.publish(2))

    def test_bad_body(self):
        original = self.body.read_text()
        for bad in (original.replace('## Evidence', 'Evidence'), original + 'extra'):
            self.body.write_text(bad)
            self.assertIn('pr.md', self.publish(2))

    def test_dirty(self):
        (self.tree/'code').write_text('edit')
        self.publish(2)
        self.cli(*RETIRE, code=2)

    def test_default_branch(self):
        loop = self.docs / 'loop.md'
        loop.write_text(loop.read_text().replace('feat/demo', 'main').replace(str(self.tree), str(self.repo)))
        self.assertIn('default', self.publish(2))

    def test_no_gate(self):
        self.assertIn('gate', self.cli(*PUBLISH, code=2))

    def test_gate_failure(self):
        out = self.cli(*PUBLISH, '--gate', 'true', '--gate', 'false', code=1)
        self.assertIn('completed', out)
        self.assertNotIn('feat/demo', self.git(self.remote, 'branch'))
        self.publish()

    def test_unmerged(self):
        self.env['STATE'] = 'OPEN'
        self.assertIn('MERGED', self.cli(*RETIRE, code=2))

    def test_approval(self):
        for answers in ([], [dict(self.answer, pull=URL+'0')], [dict(self.answer, answer='decline')],
                        [dict(self.answer, status='open')], [dict(self.answer, kind='choice')]):
            with self.subTest(answers=answers):
                self.env['ANSWERS'] = json.dumps(answers)
                self.assertIn('accept', self.cli(*RETIRE, '--approved-in-chat', code=2))

    def test_chat_and_hold(self):
        self.config.write_text('repos = []')
        self.assertIn('--approved-in-chat', self.cli(*RETIRE, code=2))
        self.cli('retire', 'x-1', '--keep', 'needs review', '--approved-in-chat')
        self.assertEqual(self.status.read_text(), 'open')
        self.assertIn('docket hold x-1 --reason needs review', self.calls.read_text())
        self.assertNotIn('question ls', self.calls.read_text())

    def test_live_child(self):
        self.terminals[1]['state'] = 'live'
        self.terms.write_text(json.dumps(self.terminals))
        self.assertIn('t2', self.cli(*RETIRE, code=2))

    def test_wrong_terminal(self):
        self.terminals[0]['labels']['ticket'] = 'x-2'
        self.terms.write_text(json.dumps(self.terminals))
        self.assertIn('t1', self.cli(*RETIRE, code=2))

    def test_untracked(self):
        (self.tree/'.pi').symlink_to(self.repo)
        self.cli(*RETIRE, code=2)
        self.publish(2)
        (self.tree/'.pi').unlink()
        (self.tree/'notes').touch()
        self.cli(*RETIRE, code=2)
        self.publish(2)

    def test_retire(self):
        (self.tree/'.pi').mkdir()
        (self.tree/'.pi/log').touch()
        self.publish()
        self.git(self.tree, 'push', '-q', 'origin', 'HEAD:main')
        out = self.cli(*RETIRE)
        self.assertIn('Cleaned previews for build', out)
        self.assertIn('Cleaned previews for try-it-x-1', out)
        self.assertFalse(self.tree.exists())
        self.assertNotIn('feat/demo', self.git(self.repo, 'branch'))
        self.assertEqual(self.terms.read_text(), '[]')
        self.assertEqual(self.status.read_text(), 'closed')
        self.assertEqual(self.git(self.repo, 'rev-parse', 'HEAD'), self.git(self.remote, 'rev-parse', 'main'))
        self.cli(*RETIRE)
        self.assertEqual(self.calls.read_text().count('docket close'), 1)

    def test_retry(self):
        self.env['FAIL_PREVIEW'] = '1'
        self.assertIn('remaining', self.cli(*RETIRE, code=1))
        self.assertEqual(self.status.read_text(), 'closed')
        self.assertNotIn('hc kill', self.calls.read_text())
        del self.env['FAIL_PREVIEW']
        self.cli(*RETIRE)
        self.assertFalse(self.tree.exists())
        self.assertEqual(self.calls.read_text().count('docket close'), 1)

    def test_hidden_edit(self):
        self.git(self.tree, 'update-index', '--assume-unchanged', 'code')
        (self.tree/'code').write_text('private edit')
        self.cli(*RETIRE, code=2)
        self.assertEqual((self.tree/'code').read_text(), 'private edit')

    def test_post_merge_commit(self):
        self.publish()
        self.git(self.tree, 'push', '-q', 'origin', 'HEAD:main')
        self.git(self.tree, 'commit', '-q', '--allow-empty', '-m', 'not merged')
        self.assertIn('not merged', self.cli(*RETIRE, code=1))
        self.assertEqual(self.status.read_text(), 'in_progress')
        self.assertNotIn('hc kill', self.calls.read_text())
        self.assertTrue(self.tree.exists())

    def test_merge_conflict_stays_in_tree(self):
        for repo, value in [(self.repo, 'default'), (self.tree, 'build')]:
            (repo/'code').write_text(value)
            self.git(repo, 'commit', '-qam', value)
        self.git(self.repo, 'push', '-q', 'origin', 'main')
        self.assertIn('failed at merge', self.publish(1))
        self.assertIn('UU code', self.git(self.tree, 'status', '--porcelain'))
        self.assertNotIn('feat/demo', self.git(self.remote, 'branch'))

    def test_sync_failure_keeps_ticket_and_terminal(self):
        (self.tree/'code').write_text('remote')
        self.git(self.tree, 'commit', '-qam', 'remote')
        self.git(self.tree, 'push', '-q', 'origin', 'HEAD:main')
        (self.repo/'code').write_text('local')
        self.assertIn('failed at sync_main', self.cli(*RETIRE, code=1))
        self.assertEqual(self.status.read_text(), 'in_progress')
        self.assertNotIn('hc kill', self.calls.read_text())

    def test_no_records(self):
        self.git(self.repo, 'add', 'builds')
        self.git(self.repo, 'commit', '-qm', 'records')
        self.git(self.repo, 'push', '-q', 'origin', 'main')
        self.assertIn('nothing', self.cli(*RECORDS, code=2))

    def test_records(self):
        for filename in ('tickets/x-1.md', 'questions/q', 'builds/x-1/evidence/private', 'other'):
            path = self.repo / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('---\nid: x-1\nstatus: closed\n---\n')
        (self.repo/'code').write_text('local')
        before = self.git(self.repo, 'status', '--porcelain')
        self.assertIn(URL, self.cli(*RECORDS))
        self.assertEqual(self.git(self.repo, 'status', '--porcelain'), before)
        self.assertEqual(self.git(self.remote, 'diff', '--name-only', 'main', 'chore/x-1-records').splitlines(),
                         ['builds/x-1/loop.md', 'builds/x-1/pr.md', 'builds/x-1/report.md',
                          'questions/q', 'tickets/x-1.md'])
        body = (self.root/'body').read_text()
        for text in ('## Summary', '## Evidence', '## Merge Danger', 'x-1', 'builds: 3'):
            self.assertIn(text, body)
        self.assertTrue(body.rstrip().endswith(FOOTER))
        self.assertEqual(self.git(self.repo, 'worktree', 'list').count('\n'), 1)
