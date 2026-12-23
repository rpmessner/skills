"""Claude Code builds: the session lookup a resume needs, and how messages reach a live session."""
import json
from pathlib import Path
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import launch  # noqa: E402

SESSION = '0f1e2d3c-4b5a-6978-8a9b-0c1d2e3f4a5b'


def fake_output(rows):
    def output(*args, **_):
        if args[:2] == ('hc', 'get'):
            return json.dumps(rows[args[2]])
        raise AssertionError(f'unexpected call {args}')
    return output


class ClaudeSessionTest(unittest.TestCase):
    def lookup(self, argv):
        with mock.patch.object(launch, 'output', fake_output({'t9': {'argv': argv}})):
            return launch.terminal_session_id('claude', 't9')

    def test_started_build_names_its_session(self):
        argv = ['env', 'DEVSERVE_OWNER=x', *launch.claude_command('claude-haiku-5-5', '--session-id', SESSION, 'Read brief')]
        self.assertEqual(self.lookup(argv), SESSION)

    def test_resumed_build_names_its_session(self):
        self.assertEqual(self.lookup(launch.claude_command('claude-haiku-5-5', '--resume', SESSION)), SESSION)

    def test_no_session_flag_or_bad_value_is_unknown(self):
        self.assertIsNone(self.lookup(['claude', '--model', 'claude-haiku-5-5', 'Read brief']))
        self.assertIsNone(self.lookup(['claude', '--session-id', 'not-a-uuid']))
        self.assertIsNone(self.lookup(['claude', '--session-id']))

    def test_unreadable_terminal_is_unknown(self):
        def output(*_, **__):
            raise launch.subprocess.CalledProcessError(3, 'hc')
        with mock.patch.object(launch, 'output', output):
            self.assertIsNone(launch.terminal_session_id('claude', 't9'))


class ClaudeSendTest(unittest.TestCase):
    def send(self, message, harness=None):
        calls = []

        def output(*args, **_):
            calls.append(args)
            if args[:2] == ('hc', 'get'):
                return json.dumps({'status': {'app': 'claude-code', 'state': 'idle'}})
            return ''
        with mock.patch.object(launch, 'output', output):
            launch.send_to_build('t9', message, harness=harness)
        return calls

    def test_slash_text_goes_as_a_message_not_pi_keys(self):
        for harness in ('claude', None):
            with self.subTest(harness=harness):
                calls = self.send('/compact', harness)
                self.assertEqual(calls[-1], ('hc', 'send', 't9', '/compact'))
                self.assertFalse(any(c[:2] == ('hc', 'keys') for c in calls))


if __name__ == '__main__':
    unittest.main()
