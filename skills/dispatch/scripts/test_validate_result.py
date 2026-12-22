import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest

SCRIPT = Path(__file__).resolve().with_name('validate_result.py')
REPO = SCRIPT.parents[3]
HEAD = 'a' * 40
BASE = 'b' * 40
VERDICT = textwrap.dedent(f'''\
    ---
    verdict: pass
    ticket: sk-x
    round: 2
    head: {HEAD}
    base: {BASE}
    reviewer:
      worker: reviewer
      harness: pi
      model: anthropic/claude-opus-5-5
      terminal: t9
    {{extra}}
    ---

    Review prose is not part of the wire record.
''')
FINDING = textwrap.dedent('''\
    findings:
      - severity: important
        axis: spec
        where: sample.py:10
        what: Expected a positive round.
        fix: Refuse a non-positive round.
''').rstrip()


class ValidateResultTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'result'

    def cli(self, kind, text, *args, script=SCRIPT):
        self.path.write_text(text, encoding='utf-8')
        return subprocess.run([sys.executable, '-I', script, kind, self.path, *args],
                              capture_output=True, text=True, timeout=10)

    def verdict(self, kind='pass', extra=''):
        return VERDICT.format(extra=extra).replace('verdict: pass', f'verdict: {kind}')

    def test_accepts_all_verdict_variants(self):
        for outcome, extra in [('pass', FINDING.replace('important', 'minor')), ('findings', FINDING),
                               ('sent-back', 'reasons:\n  - checks-failed\n  - conflicts')]:
            with self.subTest(outcome=outcome):
                result = self.cli('verdict', self.verdict(outcome, extra), '--head', HEAD)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)['verdict'], outcome)

    def test_refuses_malformed_verdicts(self):
        failed_cases = [
            (self.verdict('findings', FINDING.replace('important', 'minor')), 'critical or important'),
            (self.verdict().replace(HEAD, HEAD[:-1]), 'head'),
            (self.verdict().replace(f'head: {HEAD}\n', ''), 'head'),
            (self.verdict('sent-back'), 'reasons'),
            (self.verdict('findings', FINDING.replace('axis: spec', 'axis: style')), 'axis'),
            (self.verdict('pass', FINDING), 'minor'),
        ]
        for text, error in failed_cases:
            with self.subTest(error=error, text=text):
                result = self.cli('verdict', text)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)

    def test_refuses_a_stale_verdict(self):
        result = self.cli('verdict', self.verdict(), '--head', BASE)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('stale', result.stderr)

    def test_owner_recovery_requires_ask_id(self):
        data = dict(outcome='owner', reason='Needs owner input',
                    evidence='Filed question sk-q-0123456789abcdef')
        missing = self.cli('recovery', json.dumps(data))
        self.assertEqual(missing.returncode, 1, missing.stderr)
        self.assertEqual(missing.stdout, '')
        self.assertIn('waits_on', missing.stderr)

        for ask_id in ('sk-q-0123456789abcdef', 'sk-s-0123456789abcdef'):
            with self.subTest(ask_id=ask_id):
                record = dict(data, waits_on=ask_id)
                result = self.cli('recovery', json.dumps(record))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), record)

    def test_refuses_malformed_recovery_ask_ids(self):
        for ask_id in (None, 123, 'sk-xr6.59', 'sk-q-1234', 'sk-s-0123456789abcdeg',
                       'sk-q-0123456789abcdef\n', '../sk-s-0123456789abcdef'):
            with self.subTest(ask_id=ask_id):
                data = dict(outcome='owner', reason='Needs owner input', evidence='See the hold record',
                            waits_on=ask_id)
                result = self.cli('recovery', json.dumps(data))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, '')
                self.assertIn('waits_on', result.stderr)

    def test_accepts_other_recovery_outcomes(self):
        for outcome, extra in [('resume', {'resume_at': 'reviewing'}), ('abandon', {})]:
            with self.subTest(outcome=outcome):
                data = dict(outcome=outcome, reason='Resolved the hold', evidence='See the hold record', **extra)
                result = self.cli('recovery', json.dumps(data))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), data)

    def test_resumes_at_design_question_states(self):
        for state in ('writing_design_question', 'filing_design_question'):
            with self.subTest(state=state):
                data = dict(outcome='resume', reason='Resolved the hold', evidence='See the hold record',
                            resume_at=state)
                result = self.cli('recovery', json.dumps(data))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), data)

    def test_resume_states_follow_the_factory_manifest(self):
        checkout = self.path.parent / 'checkout'
        for relative in (SCRIPT.relative_to(REPO), Path('scripts/check_factory.py')):
            destination = checkout / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / relative, destination)
        manifest = Path('factory/factory.yaml')
        (checkout / manifest).parent.mkdir()
        before, after = 'writing_design_question', 'drafting_design_question'
        yaml = (REPO / manifest).read_text(encoding='utf-8')
        (checkout / manifest).write_text(yaml.replace(before, after), encoding='utf-8')
        script = checkout / SCRIPT.relative_to(REPO)

        data = dict(outcome='resume', reason='Resolved the hold', evidence='See the hold record', resume_at=after)
        result = self.cli('recovery', json.dumps(data), script=script)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), data)

        data['resume_at'] = before
        result = self.cli('recovery', json.dumps(data), script=script)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn('resume_at must name a runner state', result.stderr)

    def test_refuses_malformed_recovery(self):
        for overrides, error in [
            ({'outcome': 'retry'}, 'outcome'),
            ({'reason': ''}, 'reason'),
            ({'evidence': None}, 'evidence'),
            ({'outcome': 'resume'}, 'resume_at'),
            ({'outcome': 'resume', 'resume_at': 'review'}, 'runner state'),
            ({'resume_at': 'reviewing'}, 'resume only'),
        ]:
            with self.subTest(overrides=overrides):
                data = dict(outcome='owner', reason='Needs owner input', evidence='See the hold record',
                            waits_on='sk-q-0123456789abcdef')
                data.update(overrides)
                result = self.cli('recovery', json.dumps(data))
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)

    def test_refuses_duplicate_recovery_outcome(self):
        result = self.cli('recovery', '{"outcome":"abandon","outcome":"owner",'
                          '"reason":"Resolved the hold","evidence":"See the hold record"}')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('duplicate', result.stderr)

    def test_accepts_each_answerer_outcome(self):
        for data in [
            {'outcome': 'answered', 'answer': 'Use the existing parser.',
             'citation': 'docs/specs/parser.md#parser-selection'},
            {'outcome': 'owner', 'question_id': 'sk-q-0123456789abcdef'},
        ]:
            with self.subTest(data=data):
                result = self.cli('answerer', json.dumps(data))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), data)

    def test_refuses_missing_or_mixed_answerer_outcomes(self):
        for data, error in [
            ({}, 'outcome must be answered or owner'),
            ({'outcome': 'answered'}, 'answer must be a non-empty string'),
            ({'outcome': 'answered', 'answer': 'Use the existing parser.'},
             'citation must be a non-empty string'),
            ({'outcome': 'unknown'}, 'outcome must be answered or owner'),
            ({'outcome': 'answered', 'answer': ' \n', 'citation': 'sk-x'},
             'answer must be a non-empty string'),
            ({'outcome': 'answered', 'answer': 'Use the existing parser.', 'citation': 123},
             'citation must be a non-empty string'),
            ({'outcome': 'owner'}, 'question_id must be a non-empty string'),
            ({'outcome': 'owner', 'question_id': 'sk-q-0123456789abcdef', 'answer': None},
             "unexpected field(s) for owner: 'answer'"),
            ({'outcome': 'owner', 'question_id': 'sk-q-0123456789abcdef', 'note': 'Filed'},
             "unexpected field(s) for owner: 'note'"),
            ({'outcome': 'answered', 'answer': 'Use the existing parser.', 'citation': 'sk-x',
              'question_id': 'sk-q-0123456789abcdef'}, "unexpected field(s) for answered: 'question_id'"),
        ]:
            with self.subTest(data=data):
                result = self.cli('answerer', json.dumps(data))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, '')
                self.assertIn(error, result.stderr)

    def test_refuses_invalid_docket_question_ids(self):
        for question_id in ['sk-xr6.45', 'sk-q-1234', 'sk-q-0123456789abcdeg',
                            'sk-q-0123456789abcdef\n', '../sk-q-0123456789abcdef']:
            with self.subTest(question_id=question_id):
                result = self.cli('answerer', json.dumps({'outcome': 'owner', 'question_id': question_id}))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, '')
                self.assertIn('question_id must be a Docket question ID', result.stderr)

    def test_refuses_invalid_answerer_json(self):
        for text, error in [
            ('[]', 'answerer result must be a JSON object'),
            ('{"outcome":', 'Expecting value'),
            ('{"outcome":"answered","outcome":"owner","question_id":"sk-q-0123456789abcdef"}',
             "duplicate JSON key 'outcome'"),
            ('{"outcome":"answered","answer":NaN,"citation":"sk-x"}', 'invalid JSON constant NaN'),
        ]:
            with self.subTest(text=text):
                result = self.cli('answerer', text)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, '')
                self.assertIn(error, result.stderr)
