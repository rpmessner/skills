import json
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest

SCRIPT = Path(__file__).with_name('validate_result.py')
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

    def cli(self, kind, text, *args):
        self.path.write_text(text, encoding='utf-8')
        return subprocess.run([sys.executable, '-I', SCRIPT, kind, self.path, *args],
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

    def test_accepts_recovery_outcomes(self):
        for outcome, extra in [('resume', {'resume_at': 'reviewing'}), ('owner', {}), ('abandon', {})]:
            with self.subTest(outcome=outcome):
                data = dict(outcome=outcome, reason='Resolved the hold', evidence='See the hold record', **extra)
                result = self.cli('recovery', json.dumps(data))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), data)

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
                data = dict(outcome='owner', reason='Needs owner input', evidence='Filed question sk-q-1')
                data.update(overrides)
                result = self.cli('recovery', json.dumps(data))
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)

    def test_refuses_duplicate_recovery_outcome(self):
        result = self.cli('recovery', '{"outcome":"abandon","outcome":"owner",'
                          '"reason":"Resolved the hold","evidence":"See the hold record"}')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('duplicate', result.stderr)
