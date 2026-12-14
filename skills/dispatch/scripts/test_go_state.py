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
    def run_script(self, tickets, queued=(), running=()):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        docket = Path(temp.name) / 'docket'
        docket.write_text(
            f'#!{sys.executable}\nimport json,sys\n'
            f'tickets={tickets!r}\nqueued={queued!r}\n'
            'if sys.argv[1:]==["ls","--json"]: print(json.dumps(tickets))\n'
            'elif sys.argv[1:]==["ready","--go","--json"]:\n'
            '    if queued is None: sys.exit(2)\n'
            '    print(json.dumps([t for t in tickets if t["id"] in queued]))\n'
            'elif sys.argv[1:]==["capacity","--json"]:\n'
            f'    print(json.dumps({{"ids": {running!r}, "running": {len(running) if running is not None else None}}}))\n'
            'else: sys.exit(2)\n')
        docket.chmod(0o755)
        result = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True,
                                env={**os.environ, 'PATH': temp.name})
        return result, (json.loads(result.stdout) if result.stdout else None)

    def test_only_hidden_marks_need_attention_without_herdr(self):
        result, out = self.run_script(
            [ticket('a-1', 'in_progress', go=GO), ticket('a-2', 'open', go=GO),
             ticket('a-3', 'open'), ticket('a-4', 'closed', go=GO),
             ticket('a-5', 'open', go=GO, kind='epic')], queued=['a-2'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(out, {'go_outside_queue': []})

    def test_go_mark_on_blocked_or_deferred_ticket_is_reported(self):
        result, out = self.run_script(
            [ticket('a-1', 'open', go=GO, blocked_by=['a-9']), ticket('a-2', 'deferred', go=GO)])
        self.assertEqual(result.returncode, 3)
        self.assertEqual([(r['id'], r['status'], r['blocked_by']) for r in out['go_outside_queue']],
                         [('a-1', 'open', ['a-9']), ('a-2', 'deferred', [])])

    def test_live_primary_and_held_secondary_are_not_hidden_marks(self):
        result, out = self.run_script(
            [ticket('a-1', 'open', go=GO), ticket('a-2', 'open', go=GO),
             ticket('a-3', 'open', go=GO, blocked_by=['a-1'])],
            queued=['a-2'], running=['a-1'])
        self.assertEqual(result.returncode, 3, result.stderr)
        self.assertEqual([r['id'] for r in out['go_outside_queue']], ['a-3'])

    def test_unknown_running_count_cannot_establish_hidden_marks(self):
        result, out = self.run_script([ticket('a-1', 'open', go=GO)], running=None)
        self.assertEqual(result.returncode, 1)
        self.assertIsNone(out)
        self.assertIn('cannot verify live ticket labels', result.stderr)

    def test_unreadable_queue_is_unknown_not_empty(self):
        result, out = self.run_script([ticket('a-1', 'open', go=GO)], queued=None)
        self.assertEqual(result.returncode, 1)
        self.assertIsNone(out)
        self.assertIn('go-state:', result.stderr)


if __name__ == '__main__':
    unittest.main()
