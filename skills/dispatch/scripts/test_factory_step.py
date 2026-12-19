"""factory_step with one stage-log write that fails: the recovery names every skipped stage,
and a later procedure logs on-graph from the stage the log really holds."""
import contextlib
import io
import json
import os
from pathlib import Path
import shlex
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import launch  # noqa: E402
import loop_record  # noqa: E402

TICKET = 'sk-replay'


class FactoryStepFailureTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.loop = Path(temp.name) / 'loop.md'
        self.loop.write_text(f'# Loop: {TICKET}\n\n- Tickets: {TICKET}\n')
        self.calls = 0
        self.fail_at = None  # record_stage call number that fails once
        self.docket_stage = None

        def fake_docket(*args):
            if args[:3] == ('doc', 'path', 'loop'):
                return f'{self.loop}\n'
            if args[0] == 'show':
                return json.dumps({'stage': self.docket_stage})
            if args[0] == 'stage':
                self.docket_stage = args[2]
                return ''
            raise AssertionError(args)

        real_record_stage = loop_record.record_stage

        def failing_record_stage(*args, **kwargs):
            self.calls += 1
            if self.calls == self.fail_at:
                raise ValueError('docket stage timed out')
            return real_record_stage(*args, **kwargs)

        for patch in (
            mock.patch.object(loop_record, '_docket', fake_docket),
            mock.patch.object(loop_record, 'check_coordinator', lambda address: None),
            mock.patch.object(loop_record, 'record_stage', failing_record_stage),
            mock.patch.object(launch, 'document', lambda ticket, kind: self.loop),
            mock.patch.dict(os.environ, {'HC_TERMINAL_ID': 't1'}),
        ):
            patch.start()
            self.addCleanup(patch.stop)

    def entries(self):
        return loop_record.parse_stage_log(self.loop.read_text())

    def stage(self):
        return loop_record.current_stage(self.entries())

    def step(self, procedure):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            launch.factory_step(TICKET, procedure, reason='r', evidence='e')
        return err.getvalue()

    def fail_next_write(self, nth=1):
        self.fail_at = self.calls + nth

    def printed_stages(self, text):
        """The --to stage of each printed recovery command, in print order."""
        stages = []
        for line in text.splitlines():
            if 'loop_record.py" stage ' in line:
                words = shlex.split(line.split('loop_record.py" ', 1)[1])
                stages.append(words[words.index('--to') + 1])
        return stages

    def run_printed(self, text):
        """The coordinator runs each printed stage command, in order, before its next procedure."""
        for line in text.splitlines():
            if 'loop_record.py" stage ' in line:
                words = shlex.split(line.split('loop_record.py" ', 1)[1])
                loop_record.record_stage(TICKET, words[words.index('--to') + 1],
                                         reason='r', evidence='e', foreman='t1')

    def test_failed_second_write_prints_every_remaining_stage_in_order(self):
        self.step('prepare')
        self.step('launch')  # the build is at build
        self.fail_next_write(2)
        err = self.step('publish visible')  # build -> review -> try-it -> publish; the second write fails
        self.assertIn('stage log not written', err)
        self.assertEqual(self.stage(), 'review')
        self.assertEqual(self.printed_stages(err), ['try-it', 'publish'])

    def test_printed_recovery_logs_every_skipped_stage_on_graph(self):
        self.fail_next_write(2)
        err = self.step('prepare')  # select, then prepare fails
        self.assertEqual(self.stage(), 'select')
        self.assertEqual(self.printed_stages(err), ['prepare'])
        self.run_printed(err)
        self.assertEqual(self.stage(), 'prepare')
        self.assertEqual(self.docket_stage, 'prepare')
        self.assertTrue(all(e['graph'] == 'allowed' for e in self.entries()))

    def test_later_procedures_log_on_graph_after_a_failed_write(self):
        self.fail_next_write(1)
        err = self.step('prepare')  # the first write fails: both stages are printed
        self.assertEqual(self.printed_stages(err), ['select', 'prepare'])
        self.assertEqual(self.entries(), [])
        self.run_printed(err)
        self.step('launch')
        self.assertEqual(self.stage(), 'build')
        self.step('abandoned')
        self.step('prepare')  # a later prepare, after the build ended
        self.assertEqual(self.stage(), 'prepare')
        self.assertEqual([(e['from'], e['to']) for e in self.entries()][-2:],
                         [('start', 'select'), ('select', 'prepare')])
        self.assertTrue(all(e['graph'] == 'allowed' for e in self.entries()))

    def test_recovery_after_a_fault_on_publish_visible_matches_the_factory_path(self):
        self.step('prepare')
        self.step('launch')
        self.fail_next_write(2)
        err = self.step('publish visible')
        self.run_printed(err)
        self.assertEqual(self.stage(), 'publish')
        self.assertEqual(self.docket_stage, 'publish')
        self.step('published')
        self.assertEqual(self.stage(), 'merge-approval')
        self.assertTrue(all(e['graph'] == 'allowed' for e in self.entries()))


if __name__ == '__main__':
    unittest.main()
