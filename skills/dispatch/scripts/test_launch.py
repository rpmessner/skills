import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name('launch.py')


NONE = 'None: nothing a user sees changes.'
PROPOSAL = 'a' * 64
LINE = f'demo-1 demo-q-1 {PROPOSAL} Keep colour'
IMAGE = f'https://github.com/test/demo/blob/{"b" * 40}/demo-1/badge/view.png?raw=true'
QUESTION = dict(id='demo-q-1', ticket='demo-1', kind='design', status='answered',
                answer={'pick': ['Keep colour']}, design_approved=True, proposal=PROPOSAL,
                approved_option='Keep colour', options=['Keep colour'], evidence=[IMAGE],
                design_options={'Keep colour': {'badge': [IMAGE]}})


class LaunchTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / 'ticket repo'
        self.tree = self.root / 'demo-build'
        self.docs = self.repo / 'builds/demo-1'
        self.brief = self.docs / 'brief.md'
        self.loop = self.docs / 'loop.md'
        self.log = self.root / 'calls'
        self.log.touch()
        self.env = dict(os.environ, PATH=f'{self.root}:{os.environ["PATH"]}',
                        LOG=str(self.log), HC_TERMINAL_ID='t75')
        self.git('init', '-q', '-b', 'main', self.repo, cwd=self.root)
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.org',
                 'commit', '-qm', 'base', '--allow-empty')
        for name in ('hc', 'docket', 'pi', 'gh'):
            stub = self.root / name
            stub.write_text(f'#!{sys.executable}\n' + '''
import json, os, sys
from pathlib import Path
name = Path(sys.argv[0]).name
args = sys.argv[1:]
with open(os.environ['LOG'], 'a') as log:
    print(json.dumps([name, *args]), file=log)
if name == 'docket' and args == ['branch', '--json']:
    if 'BRANCHES' not in os.environ:
        print("error: unknown command 'branch'. Did you mean 'docket graph'?", file=sys.stderr)
        sys.exit(2)
    if os.getcwd() == os.getenv('OTHER'):
        print('{"work_branch":"integration","default_branch":"main"}')
    else:
        print(os.environ['BRANCHES'])
elif name == 'docket' and args[:2] == ['doc', 'path']:
    kind, ticket = args[2:4]
    assert args[4:] == ([] if kind == 'loop' else ['--next'])
    print(Path.cwd() / 'builds' / ticket / (kind + '.md'))
elif name == 'hc' and args[0] == 'ls':
    rows = []
    if '--label' in args:
        if args[args.index('--label') + 1] == os.getenv('LABEL'):
            rows.append({'state':'live', 'name':'other', 'address':'t8'})
    elif os.getenv('NAME'):
        rows.append({'state':'finished', 'name':os.environ['NAME']})
    print(json.dumps({'terminals':rows}))
elif name == 'docket' and args == ['question', 'show', 'demo-q-1', '--json']:
    print(os.environ['QUESTION'])
    sys.exit(int(os.getenv('QUESTION_EXIT', '0')))
elif name == 'docket' and args == ['question', 'show', 'demo-q-2', '--json']:
    print(os.environ['SECOND'])
elif name == 'docket' and args[0] == 'show' and args[2:] == ['--json']:
    labels = ['design'] if args[1] in os.getenv('MARKED', '').split() else []
    print(json.dumps(dict(id=args[1], labels=labels, parent='demo-epic')))
elif name == 'docket' and args == ['capacity', '--json']:
    print(os.getenv('CAPACITY', '{"running":0,"next":["demo-1"]}'))
elif name == 'docket' and args == ['ready', '--go', '--json']:
    print(os.getenv('READY', '[{"id":"demo-1","pickup":"unclaimed"}]'))
elif name == 'docket' and args == ['stalled', '--json']:
    print(os.environ['STALLED'])
elif name == 'docket' and args[0] == 'hold':
    sys.exit(int(os.getenv('HOLD_ERROR','0')))
elif name == 'hc' and args[0] == 'run':
    print(json.dumps({'address':os.getenv('ADDRESS','t9')}))
elif name == 'gh' and args[:2] == ['repo','view']:
    print('trunk')
elif name == 'hc' and args == ['get','t9','--json']:
    print(os.getenv('GET', '{"state":"live","status":{"state":"working"},"turn":0}'))
else:
    sys.exit(3)
''')
            stub.chmod(0o755)

    def git(self, *args, cwd=None):
        return subprocess.check_output(['git', *args], cwd=cwd or self.repo, text=True).strip()

    def cli(self, *args, code=0, cwd=None):
        result = subprocess.run([sys.executable, SCRIPT, *args], env=self.env, cwd=cwd or self.repo,
                                capture_output=True, text=True, timeout=10)
        self.calls = [json.loads(line) for line in self.log.read_text().splitlines()]
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout.strip() if not code else result.stderr

    def prepare(self, *args, branch='feat/demo-1-launch', **kwargs):
        return self.cli('prepare', 'demo-1', '--name', 'demo-build', '--branch', branch, *args, **kwargs)

    def fill(self, design=NONE):
        text = self.brief.read_text().replace('<<FILL: Design>>', design)
        self.brief.write_text(re.sub('<<FILL: .*?>>', 'done', text))

    def sections(self):
        return {name: f'  {name} \\1  \n### Detail\n- test  '
                for name in re.findall(r'<<FILL: (.*?)>>', self.brief.read_text())}

    def fill_from(self, sections, code=0):
        source = self.root / 'input.md'
        source.write_text('\n'.join(f'## {key}\n{value}' for key, value in sections.items()))
        return self.cli('fill', 'demo-1', '--from', source, code=code)

    def test_fill_then_start(self):
        self.prepare()
        sections = dict(self.sections(), Design=NONE)
        expected = self.brief.read_text()
        for key, value in sections.items():
            expected = expected.replace(f'<<FILL: {key}>>', value)
        self.fill_from(sections)
        self.assertEqual(self.brief.read_text(), expected)
        self.assertIn('no blanks', self.fill_from(sections, code=2))
        self.assertIn('t9', self.cli('start', 'demo-1'))

    def test_fill_refuses_bad_sections_without_writing(self):
        self.prepare()
        original = self.brief.read_bytes()
        sections = self.sections()
        missing = sections.copy()
        del missing['Goal']
        for data, reasons in [(missing, ['missing: Goal']), (dict(sections, Extra='x'), ['unknown: Extra']),
                              (dict(missing, Extra='x'), ['missing: Goal', 'unknown: Extra']),
                              (dict(sections, Goal='  '), ['missing: Goal']),
                              (dict(sections, Goal='x\n## Goal\ny'), ['duplicate: Goal'])]:
            with self.subTest(reasons=reasons):
                error = self.fill_from(data, code=2)
                self.assertEqual(self.brief.read_bytes(), original)
                for reason in reasons:
                    self.assertIn(reason, error)

    def test_fill_preserves_body_line_endings_and_private_mode(self):
        self.prepare()
        self.brief.chmod(0o600)
        sections = dict(self.sections(), Goal='first\r\nsecond')
        self.fill_from(sections)
        self.assertEqual(self.brief.stat().st_mode & 0o777, 0o600)
        self.assertIn(b'first\r\nsecond\n', self.brief.read_bytes())

    def test_fill_self(self):
        self.prepare('--self', '--design', 'none')
        self.assertIn('coordinator', self.fill_from({}, code=2))
        self.assertFalse(self.brief.exists())

    def test_two_ticket_start(self):
        self.prepare('--also', 'demo-2', '--model', 'provider/test')
        self.assertIn('demo-2', self.brief.read_text())
        self.fill()
        self.assertIn('t9', self.cli('start', 'demo-1'))
        self.assertIn(['hc', 'run', '--bg', '--outlive-parent', '--json', '--name', 'demo-build',
                       '--cwd', str(self.tree), '--label', 'ticket=demo-1', '--label', 'herdr.space=demo-build',
                       '--', 'env', 'DEVSERVE_OWNER=demo-build', 'pi', '--model', 'provider/test',
                       f'Read {self.brief} and do what it says.'], self.calls)
        self.assertIn(['docket', 'hold', 'demo-2', '--reason', 'Built in the same build as demo-1',
                       '--waits-on', 'demo-1'], self.calls)
        self.assertIn('Terminal: t9', self.loop.read_text())
        self.assertIn('working', self.loop.read_text())

    def refuse_start(self):
        self.cli('start', 'demo-1', code=2)
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_start_without_prepare_says_what_to_run(self):
        error = self.cli('start', 'demo-1', code=2)
        self.assertIn('no build prepared for demo-1', error)
        self.assertIn('launch.py prepare', error)
        self.assertNotIn('Errno', error)

    def test_self_cannot_start(self):
        self.assertEqual(self.prepare('--self', '--design', 'none'), str(self.tree))
        self.assertIn('- Design: ' + NONE, self.loop.read_text())
        self.assertFalse(self.brief.exists())
        self.assertIn('- Author: coordinator\n', self.loop.read_text())
        self.assertNotIn('Terminal:', self.loop.read_text())
        self.assertIn('coordinator', self.cli('start', 'demo-1', code=2))
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_design_round(self):
        self.prepare()
        self.env.update(MARKED='demo-1', READY=json.dumps([
            dict(id='demo-1', pickup='needs_design', why='missing')]))
        template = self.brief.read_text()
        self.fill()
        self.cli('start', 'demo-1', code=2)
        self.brief.write_text(template)
        self.fill('Design round: mockups only')
        for remaining in (0, None, True):
            self.env['CAPACITY'] = json.dumps(dict(running=1, next=[], status='available', remaining=remaining))
            self.cli('start', 'demo-1', code=2)
        self.env['CAPACITY'] = json.dumps(dict(running=0, next=[], status='available', remaining=1))
        self.env['READY'] = self.env['READY'].replace('missing', 'pending')
        self.cli('start', 'demo-1', code=2)
        self.env['READY'] = self.env['READY'].replace('pending', 'missing')
        self.assertNotIn('Launch:', self.loop.read_text())
        self.assertEqual(self.cli('start', 'demo-1'), 't9')
        self.assertIn('- Design: Design round: mockups only', self.loop.read_text())

    def test_round_requires_all_labels(self):
        self.env['MARKED'] = 'demo-1'
        self.prepare('--also', 'demo-2')
        self.fill('Design round: mockups only')
        self.assertIn('demo-2', self.cli('start', 'demo-1', code=2))
        self.assertNotIn('Launch:', self.loop.read_text())

    def test_self_round(self):
        args = ('--self', '--design', 'round')
        self.prepare(*args, code=2)
        self.env['MARKED'] = 'demo-1'
        self.prepare(*args)
        self.assertIn('- Design: Design round: mockups only', self.loop.read_text())
        self.assertIn('- Report:', self.loop.read_text())

    def test_design_required(self):
        self.prepare()
        self.env['MARKED'] = 'demo-1'
        for section in ('', '## Design\nNone', '## Design\nApproved: demo-q-1', '## Design\n' + NONE):
            with self.subTest(section=section):
                self.brief.write_text('## Goal\nwork\n' + section + '\n## Done when\ntested')
                error = self.cli('start', 'demo-1', code=2)
                self.assertIn('pictured option', error)
                if 'Approved:' in section:
                    self.assertIn('TICKET QUESTION PROPOSAL OPTION', error)
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_design_approval(self):
        self.prepare()
        self.fill(LINE)
        self.env['QUESTION'] = json.dumps(QUESTION)
        self.refuse_start()  # unmarked
        self.env['MARKED'] = 'demo-1'
        self.env['QUESTION_EXIT'] = '1'
        self.refuse_start()
        del self.env['QUESTION_EXIT']
        for change in (dict(id='other'), dict(ticket='demo-epic'), dict(kind='choice'),
                       dict(status='open'), dict(answer='accept'), dict(answer={'pick': ['B']}),
                       dict(answer={'pick': ['Keep colour', 'B']}), dict(design_approved=False),
                       dict(design_approved=1), dict(proposal='b'*64), dict(approved_option='B'), None):
            with self.subTest(change=change):
                record = QUESTION.copy()
                if change:
                    record.update(change)
                else:
                    del record['design_approved']
                self.env['QUESTION'] = json.dumps(record)
                self.assertIn('pictured option', self.cli('start', 'demo-1', code=2))
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))
        self.env['QUESTION'] = json.dumps(QUESTION)
        self.assertIn('t9', self.cli('start', 'demo-1'))
        self.assertIn('- Design: ' + LINE, self.loop.read_text())

    def test_self_design(self):
        self.assertIn('--design', self.prepare('--self', code=2))
        self.env.update(MARKED='demo-1 demo-2', QUESTION=json.dumps(QUESTION),
                        SECOND=json.dumps(QUESTION).replace('demo-1', 'demo-2').replace('demo-q-1', 'demo-q-2'))
        args = ('--self', '--also', 'demo-2', '--design')
        for value in ('none', 'demo-q-1', LINE):
            self.assertIn('pictured option', self.prepare(*args, value, code=2))
        self.assertFalse(self.tree.exists())
        second = LINE.replace('demo-1', 'demo-2').replace('demo-q-1', 'demo-q-2')
        self.prepare(*args, LINE, '--design', second)
        for line in (LINE, second):
            self.assertIn('- Design: ' + line, self.loop.read_text())

    def test_design_recorded_for_a_running_build(self):
        """A build launched as None whose ticket turns out visible takes the owner's pick."""
        self.prepare()
        self.fill()
        self.cli('start', 'demo-1')
        launched = self.loop.read_text()
        self.assertIn('- Design: ' + NONE, launched)
        self.env['QUESTION'] = json.dumps(QUESTION)
        # Unlabelled ticket, then every way the pick can fail to be the owner's current one.
        self.assertIn('must agree', self.cli('design', 'demo-1', '--design', LINE, code=2))
        self.env['MARKED'] = 'demo-1'
        for change in (dict(design_approved=False), dict(status='open'), dict(proposal='b' * 64),
                       dict(answer={'pick': ['B']}), dict(kind='choice')):
            with self.subTest(change=change):
                self.env['QUESTION'] = json.dumps(dict(QUESTION, **change))
                self.assertIn('pictured option', self.cli('design', 'demo-1', '--design', LINE, code=2))
        self.env['QUESTION'] = json.dumps(QUESTION)
        for value in ('none', 'round', NONE, 'Design round: mockups only', 'demo-q-1'):
            with self.subTest(value=value):
                self.cli('design', 'demo-1', '--design', value, code=2)
        self.assertEqual(self.loop.read_text(), launched)

        self.cli('design', 'demo-1', '--design', LINE)
        text = self.loop.read_text()
        self.assertEqual(re.findall(r'^- Design: *(.*)$', text, re.M), [LINE])
        self.assertIn('- Design replaced: ' + NONE, text)
        self.assertEqual(text.replace('- Design: ' + LINE + '\n', '').split('- Design replaced:')[0],
                         launched.replace('- Design: ' + NONE + '\n', ''))
        self.assertEqual(self.loop.stat().st_nlink, 1)
        # Same pick again changes nothing.
        self.cli('design', 'demo-1', '--design', LINE)
        self.assertEqual(self.loop.read_text(), text)

    def test_design_record_refuses_rounds_and_retired_builds(self):
        self.env.update(MARKED='demo-1', QUESTION=json.dumps(QUESTION))
        self.assertIn('no build', self.cli('design', 'demo-1', '--design', LINE, code=2))
        self.prepare('--self', '--design', 'round')
        before = self.loop.read_text()
        self.assertIn('design round', self.cli('design', 'demo-1', '--design', LINE, code=2))
        self.assertEqual(self.loop.read_text(), before)
        self.git('worktree', 'remove', self.tree)
        self.assertIn('retired', self.cli('design', 'demo-1', '--design', LINE, code=2))
        self.assertEqual(self.loop.read_text(), before)

    def test_blank(self):
        self.prepare()
        self.refuse_start()

    def test_held_despite_capacity(self):
        self.prepare()
        self.fill()
        self.env['READY'] = '[{"id":"demo-1","pickup":"held"}]'
        self.assertIn('docket release', self.cli('start', 'demo-1', code=2))
        self.assertNotIn('Launch:', self.loop.read_text())
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_stopped_pickup_points_to_existing_build_before_availability_check(self):
        self.prepare()
        self.fill()
        self.env['LABEL'] = 'ticket=demo-1'
        for kind in ('turn_ended', 'build_blocked', 'build_error'):
            with self.subTest(kind=kind):
                self.env['READY'] = json.dumps([{'id': 'demo-1', 'pickup': kind}])
                self.env['STALLED'] = json.dumps({'tickets': [
                    {'id': 'other', 'accounted': {'kind': kind, 'terminal': 't2'}},
                    {'id': 'demo-1', 'accounted': {'kind': kind, 'terminal': 't7'}}]})
                error = self.cli('start', 'demo-1', code=2)
                self.assertIn('hc read t7', error)
                self.assertIn('no second build', error)
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_review_masks_terminal_use_ticket_label_or_explain_lookup(self):
        self.prepare()
        self.fill()
        self.env['READY'] = '[{"id":"demo-1","pickup":"turn_ended"}]'
        self.env['STALLED'] = '{"tickets":[{"id":"demo-1","accounted":{"kind":"in_review"}}]}'
        self.assertIn('hc ls --label ticket=demo-1', self.cli('start', 'demo-1', code=2))
        self.env['LABEL'] = 'ticket=demo-1'
        self.assertIn('hc read t8', self.cli('start', 'demo-1', code=2))
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_missing_pickup(self):
        self.prepare()
        self.fill()
        self.env['READY'] = '[{"id":"other","pickup":"unclaimed"}]'
        self.refuse_start()

    def test_unretired_self_change(self):
        self.prepare('--self', '--design', 'none')
        original = self.loop.read_bytes()
        self.cli('prepare', 'demo-1', '--name', 'second', '--branch', 'feat/second', code=2)
        self.assertEqual(self.loop.read_bytes(), original)
        self.assertFalse((self.root/'second').exists())

    def test_retirement_stopped_before_branch_removal(self):
        self.prepare('--self', '--design', 'none')
        original = self.loop.read_bytes()
        self.git('worktree', 'remove', self.tree)
        self.assertIn('inspect existing build', self.prepare('--self', '--design', 'none', branch='feat/second', code=2))
        self.assertEqual(self.loop.read_bytes(), original)
        self.assertFalse(self.tree.exists())

    def test_parked_despite_free_slots(self):
        self.prepare()
        self.fill()
        self.env['CAPACITY'] = '{"status":"parked","running":1,"remaining":2,"next":[]}'
        error = self.cli('start', 'demo-1', code=2)
        self.assertIn('demo-1: this project is parked; only the owner brings it back', error)
        self.assertFalse(any(c[:2] in (['hc', 'run'], ['docket', 'hold']) for c in self.calls))

    def test_build_limit_refusal(self):
        self.prepare()
        self.fill()
        for status, remaining, advice in (
                ('global limit unset', None, 'owner must set the build limit'),
                ('limit reached', 0, 'wait for a running build to finish')):
            self.env['CAPACITY'] = json.dumps({'status': status, 'running': 1,
                                               'remaining': remaining, 'next': []})
            for pickup in ('waiting_for_slot', 'unclaimed'):
                with self.subTest(status=status, pickup=pickup):
                    self.env['READY'] = json.dumps([{'id': 'demo-1', 'pickup': pickup}])
                    error = self.cli('start', 'demo-1', code=2)
                    self.assertIn(status, error)
                    self.assertIn(advice, error)
        self.assertFalse(any(c[:2] == ['hc', 'run'] for c in self.calls))

    def test_legacy_capacity_uses_next(self):
        self.prepare()
        self.fill()
        self.env['CAPACITY'] = json.dumps({'status': 'no limit configured', 'running': 0,
                                           'remaining': None, 'next': ['demo-1']})
        self.assertIn('t9', self.cli('start', 'demo-1'))

    def test_no_capacity(self):
        self.prepare()
        self.fill()
        self.env['CAPACITY'] = '{"running":1,"next":["demo-11"]}'
        self.refuse_start()

    def test_unreadable_herdr(self):
        self.prepare()
        self.fill()
        self.env['CAPACITY'] = '{"running":null,"next":["demo-1"]}'
        self.refuse_start()

    def test_late_label(self):
        self.prepare('--also', 'demo-2')
        self.fill()
        self.env['LABEL'] = 'ticket=demo-2'
        self.refuse_start()

    def test_changed_target(self):
        self.prepare()
        self.fill()
        self.git('switch', '-q', '--detach', cwd=self.tree)
        self.refuse_start()

    def test_exited_never_relaunches(self):
        self.prepare()
        self.fill()
        self.env['GET'] = '{"state":"finished","turn":1,"status":{"state":"done"}}'
        self.cli('start', 'demo-1', code=1)
        self.assertIn('Terminal: t9', self.loop.read_text())
        self.assertIn('finished', self.loop.read_text())
        self.cli('start', 'demo-1', code=2)
        self.assertEqual(sum(c[:2] == ['hc', 'run'] for c in self.calls), 1)

    def test_idle_does_not_confirm(self):
        self.prepare()
        self.fill()
        self.env['GET'] = '{"state":"live","turn":0,"status":{"state":"idle"}}'
        self.cli('start', 'demo-1', code=1)
        self.assertTrue(any(c[:3] == ['hc', 'wait', 't9'] for c in self.calls))
        self.assertIn('idle', self.loop.read_text())

    def test_turn_confirms_without_status(self):
        self.prepare()
        self.fill()
        self.env['GET'] = '{"state":"live","turn":1,"status":null}'
        self.cli('start', 'demo-1')
        self.assertIn('turn=1', self.loop.read_text())

    def test_failed_hold_is_not_a_launch_refusal(self):
        self.prepare('--also', 'demo-2')
        self.fill()
        self.env['HOLD_ERROR'] = '2'
        self.assertIn('demo-2', self.cli('start', 'demo-1', code=1))
        self.assertIn('Terminal: t9', self.loop.read_text())

    def test_missing_address_is_not_confirmation(self):
        self.prepare()
        self.fill()
        self.env['ADDRESS'] = ''
        self.cli('start', 'demo-1', code=1)
        self.assertFalse(any(c[:2] == ['hc', 'get'] for c in self.calls))

    def test_uncached_remote_default(self):
        self.git('remote', 'add', 'origin', 'https://github.com/example/example.git')
        self.assertIn('default', self.prepare(branch='trunk', code=2))
        self.assertFalse(self.tree.exists())

    def test_malformed_capacity(self):
        self.prepare()
        self.fill()
        self.env['CAPACITY'] = '{"running":"unknown","next":["demo-1"]}'
        self.refuse_start()

    def test_also_cannot_expand_to_extra_tickets(self):
        self.assertIn('invalid ticket', self.prepare('--also', 'demo-2 demo-3', code=2))
        self.assertFalse(self.tree.exists())

    def test_no_loop_field_injection(self):
        self.prepare('--model', 'provider/model\n- Tickets: demo-1 demo-9', code=2)
        self.assertFalse(self.tree.exists())

    def test_explicit_new_path(self):
        target = self.root / 'another folder'
        self.prepare('--worktree', target)
        self.assertEqual(self.git('branch', '--show-current', cwd=target), 'feat/demo-1-launch')
        self.assertIn(str(target), self.loop.read_text())

    def test_shared_loop_cannot_append_to_another_file(self):
        self.prepare()
        self.fill()
        original = self.loop.read_bytes()
        os.link(self.loop, self.repo / 'unrelated')
        self.refuse_start()
        self.assertEqual((self.repo / 'unrelated').read_bytes(), original)

    def test_work_branch(self):
        remote = self.root/'origin.git'
        self.git('init', '-q', '--bare', '-b', 'main', remote)
        self.git('remote', 'add', 'origin', remote)
        self.git('push', '-q', 'origin', 'main')
        self.git('switch', '-qc', 'work')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.org',
                 'commit', '-qm', 'integration', '--allow-empty')
        self.git('push', '-q', 'origin', 'work')
        self.git('switch', '-q', 'main')
        self.env['BRANCHES'] = '{"work_branch":"work","default_branch":"main"}'
        self.assertIn('work branch', self.prepare(branch='work', code=2))
        self.assertIn('default', self.prepare(branch='main', code=2))
        self.prepare()
        target = self.git('rev-parse', 'origin/work')
        self.assertEqual(self.git('rev-parse', 'HEAD', cwd=self.tree), target)
        self.assertIn(f'- Base SHA: {target}', self.loop.read_text())

    def test_default_branch(self):
        self.assertIn('default', self.prepare(branch='main', code=2))

    def test_other_repo_work_branch(self):
        other = self.root/'other'
        self.git('clone', '-q', self.repo, other)
        self.git('worktree', 'add', '-qb', 'integration', self.tree, cwd=other)
        self.env['BRANCHES'] = '{"work_branch":"main","default_branch":"main"}'
        self.env['OTHER'] = str(other)
        self.assertIn('work branch', self.prepare('--worktree', self.tree, branch='integration', code=2))

    def test_other_repo_default(self):
        self.git('symbolic-ref', 'refs/remotes/origin/HEAD', 'refs/remotes/origin/trunk')
        self.git('worktree', 'add', '-qb', 'trunk', self.tree)
        self.assertIn('default', self.prepare('--worktree', self.tree, branch='trunk', code=2))

    def test_detached(self):
        self.git('worktree', 'add', '-q', '--detach', self.tree)
        self.assertIn('detached', self.prepare('--worktree', self.tree, code=2))

    def test_wrong_branch(self):
        self.git('worktree', 'add', '-qb', 'other', self.tree)
        self.assertIn('branch', self.prepare('--worktree', self.tree, code=2))

    def test_name_in_use(self):
        self.env['NAME'] = 'demo-build'
        self.assertIn('name', self.prepare(code=2))
        self.assertFalse(self.tree.exists())

    def test_live_label(self):
        self.env['LABEL'] = 'ticket=demo-1'
        self.assertIn('demo-1', self.prepare(code=2))
        self.assertFalse(self.tree.exists())

    def test_existing_brief(self):
        self.docs.mkdir(parents=True)
        self.brief.write_text('keep')
        self.prepare(code=2)
        self.assertFalse(self.loop.exists())
        self.assertFalse(self.tree.exists())
        self.assertEqual(self.brief.read_text(), 'keep')

    def test_not_main_checkout(self):
        self.git('worktree', 'add', '-qb', 'other', self.tree)
        self.assertIn('main checkout', self.prepare(cwd=self.tree, code=2))

    def test_prepare(self):
        self.assertEqual(self.prepare(), str(self.brief))
        self.assertEqual(self.git('branch', '--show-current', cwd=self.tree), 'feat/demo-1-launch')
        text = self.brief.read_text()
        self.assertIn('## Design\n<<FILL: Design>>\n\n## Done when', text)
        self.assertIn('beyond the Design section, stop', text)
        for item in ('hc send t75', 'hc kill', 'guard refuses', 'docket hold', '<<FILL: Goal>>',
                     str(self.repo), str(self.tree), str(self.docs / 'report.md'), self.git('rev-parse', 'HEAD')):
            self.assertIn(item, text)
        for item in ('openai-codex/gpt-6.3-astra', 'demo-build', 'feat/demo-1-launch', str(self.brief),
                     'Fix rounds: 0', self.git('rev-parse', 'HEAD')):
            self.assertIn(item, self.loop.read_text())
