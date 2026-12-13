import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name('go-state.py')
GO = {'by': 'owner', 'at': '2026-12-13T21:47:13Z'}


def ticket(ticket_id, status, go=None, kind='task', blocked_by=()):
    return {'id': ticket_id, 'title': ticket_id, 'status': status, 'type': kind,
            'go': go, 'blocked_by': list(blocked_by)}


class GoStateTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.bin = Path(self.temp.name)

    def stub(self, name, body):
        path = self.bin / name
        path.write_text(f'#!{sys.executable}\nimport json,sys\n{body}\n')
        path.chmod(0o755)

    def run_script(self, tickets, queued=(), live=(), hc_fails=False):
        self.stub('docket', (
            f'tickets={tickets!r}\nqueued={list(queued)!r}\n'
            'if sys.argv[1:]==["ls","--json"]: print(json.dumps(tickets))\n'
            'elif sys.argv[1:]==["ready","--go","--json"]:\n'
            '    print(json.dumps([t for t in tickets if t["id"] in queued]))\n'
            'else: sys.exit(2)'))
        self.stub('hc', (
            f'live={list(live)!r}\n'
            + ('sys.exit(1)\n' if hc_fails else '')
            + 'assert sys.argv[1:3]==["ls","--label"] and sys.argv[4:]==["--json"], sys.argv\n'
            'wanted=sys.argv[3].removeprefix("ticket=")\n'
            'rows=[{"address":"t1","state":"live"}] if wanted in live else []\n'
            'print(json.dumps({"hidden_finished":0,"terminals":rows}))'))
        result = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True,
                                env={**os.environ, 'PATH': str(self.bin)})
        return result, (json.loads(result.stdout) if result.stdout else None)

    def test_go_marked_claim_with_no_build_is_reported(self):
        # The incident: sk-9ro.3 was in_progress with an owner go mark and no terminal.
        result, out = self.run_script([ticket('sk-9ro.3', 'in_progress', go=GO)])
        self.assertEqual(result.returncode, 3, result.stderr)
        self.assertEqual(out['stale_claims'], [{'id': 'sk-9ro.3', 'title': 'sk-9ro.3', 'go': True}])
        self.assertEqual(out['go_outside_queue'], [])

    def test_claim_with_a_live_build_and_queued_go_work_are_quiet(self):
        result, out = self.run_script(
            [ticket('a-1', 'in_progress', go=GO), ticket('a-2', 'open', go=GO),
             ticket('a-3', 'open'), ticket('a-4', 'closed', go=GO),
             ticket('a-5', 'in_progress', kind='epic')],
            queued=['a-2'], live=['a-1'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(out, {'stale_claims': [], 'go_outside_queue': []})

    def test_unmarked_stale_claim_is_reported_without_go(self):
        result, out = self.run_script([ticket('a-1', 'in_progress')])
        self.assertEqual(result.returncode, 3)
        self.assertEqual(out['stale_claims'][0]['go'], False)

    def test_go_mark_on_blocked_or_deferred_ticket_is_reported(self):
        result, out = self.run_script(
            [ticket('a-1', 'open', go=GO, blocked_by=['a-9']), ticket('a-2', 'deferred', go=GO)])
        self.assertEqual(result.returncode, 3)
        self.assertEqual([(r['id'], r['status'], r['blocked_by']) for r in out['go_outside_queue']],
                         [('a-1', 'open', ['a-9']), ('a-2', 'deferred', [])])

    def test_unreadable_herdr_is_unknown_not_empty(self):
        result, out = self.run_script([ticket('a-1', 'in_progress')], hc_fails=True)
        self.assertEqual(result.returncode, 1)
        self.assertIsNone(out)
        self.assertIn('go-state:', result.stderr)


if __name__ == '__main__':
    unittest.main()
