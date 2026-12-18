from datetime import datetime
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest
from unittest.mock import patch

import model_fallback as fb


REAL_AGY_QUOTA_SCREEN = (
    '● Edited 1 file (test_recheck.py) (ctrl+o to expand)\n'
    '\n'
    "⚠ You've reached your Google AI Ultra quota limit. Resets 3:32 PM.\n"
    'Upgrade your plan:\n'
    'https://antigravity.google/g1-upgrade?utm_campaign=argon_cli_limit\n'
    'Error ID: 5121387a-b7e7-4cbf-a525-6eec966a3026-47\n'
    '\n'
    '────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────\n'
    '> Auto mode: edits & safe commands auto-approved (shift+tab to cycle)\n'
    '────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────\n'
    'Antigravity CLI  quota limit reached\n'
    'Quota limit reached  (Google AI Ultra)\n'
    '\n'
    '> Upgrade your plan\n'
    '  Higher rate limits and faster quota refreshes\n'
    '  Add AI credits\n'
    '  Purchase top-up credits in your browser\n'
    '  Switch model\n'
    '  Continue with another available model (/model)\n'
    '  Not now\n'
    '  Wait until quota resets 3:32 PM\n'
    '\n'
    'Keyboard: ↑/↓ Navigate  enter Select  esc Close\n'
    '\n'
    '                                                                                                     auto · Gemini 4 Carbon · medium\n'
)


class ModelFallbackTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.state = Path(temp.name) / 'dispatch'
        patcher = patch.object(fb, 'STATE', self.state)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.factory = Path(temp.name) / 'factory'
        shutil.copytree(Path(__file__).resolve().parents[3] / 'factory', self.factory)
        patcher = patch.object(fb, 'FACTORY_DIR', self.factory)
        patcher.start()
        self.addCleanup(patcher.stop)

    def set_fallback(self, *specs):
        entries = ''.join(f"      - harness: {'agy' if s.startswith('agy:') else 'pi'}\n"
                          f"        model: {s.removeprefix('agy:')}\n" for s in specs)
        path = self.factory / 'factory.yaml'
        text = re.sub(r'(?ms)^    fallback:\n.*?(?=^    complexSlice:)', lambda _: '    fallback:\n' + entries,
                      path.read_text())
        path.write_text(text)

    def test_parse_and_canonical_specs(self):
        self.assertEqual(fb.parse('google-ai-ultra/gemini-4-neon'), ('pi', 'google-ai-ultra/gemini-4-neon'))
        self.assertEqual(fb.parse('pi:google-ai-ultra/gemini-4-neon'), ('pi', 'google-ai-ultra/gemini-4-neon'))
        self.assertEqual(fb.parse('agy:gemini-4-neon-medium'), ('agy', 'gemini-4-neon-medium'))
        self.assertEqual(fb.canonical('pi:google-ai-ultra/gemini-4-neon'), 'google-ai-ultra/gemini-4-neon')
        self.assertEqual(fb.canonical('agy:gemini-4-neon-medium'), 'agy:gemini-4-neon-medium')
        for bad in ('', 'plain', 'agy:', 'agy:bad/slash', 'agy:has space', 'pi:noslash'):
            with self.subTest(bad=bad):
                self.assertFalse(fb.valid(bad))
                with self.assertRaises(ValueError):
                    fb.canonical(bad)

    def test_agy_models_strips_spinner_and_parses_labels(self):
        raw = (
            '\r⠋ Fetching available models...\r⠙ Fetching available models...\r'
            'gemini-4-neon-medium          Gemini 4 Neon (Medium)\n'
            'gemini-4-neon-low             Gemini 4 Neon (Low)\n'
            'claude-opus-5-5-high          Claude Opus 5.5 (High)\n'
        )
        with patch.object(fb.subprocess, 'check_output', return_value=raw):
            models = fb.agy_models()
        self.assertEqual(models, {
            'gemini-4-neon-medium': 'Gemini 4 Neon (Medium)',
            'gemini-4-neon-low': 'Gemini 4 Neon (Low)',
            'claude-opus-5-5-high': 'Claude Opus 5.5 (High)',
        })

    def test_choose_falls_back_from_agy_neon_to_pi_and_filters_harness(self):
        self.state.mkdir(parents=True)
        self.set_fallback('agy:gemini-4-neon-medium', 'google-ai-ultra/gemini-4-neon', 'openai-codex/gpt-6.3-astra')
        listed = {
            'agy:gemini-4-neon-medium',
            'google-ai-ultra/gemini-4-neon',
            'openai-codex/gpt-6.3-astra',
        }
        # New launch with agy Neon unlimited picks agy.
        self.assertEqual(fb.choose('sk-1', listed, {}), 'agy:gemini-4-neon-medium')
        # Marking agy Neon limited moves new launches to Pi.
        marks = fb.update('agy:gemini-4-neon-medium', 'Error: 429 rate limit exceeded')
        self.assertEqual(fb.choose('sk-1', listed, marks), 'google-ai-ultra/gemini-4-neon')
        # In-session Pi switch skips agy entries even when unlimited.
        self.assertEqual(
            fb.choose('sk-1', listed, {}, current='google-ai-ultra/gemini-4-neon', harness='pi'),
            'openai-codex/gpt-6.3-astra',
        )
        # Clearing limit restores agy.
        marks = fb.update('agy:gemini-4-neon-medium')
        self.assertEqual(fb.choose('sk-1', listed, marks), 'agy:gemini-4-neon-medium')

    def test_choose_no_unlimited_fallback_scopes_hold_to_ticket(self):
        self.state.mkdir(parents=True)
        self.set_fallback('openai-codex/gpt-6.3-astra')
        listed = {'openai-codex/gpt-6.3-astra'}
        marks = fb.update('openai-codex/gpt-6.3-astra', 'Error: 429 rate limit exceeded')
        with self.assertRaises(ValueError) as ctx:
            fb.choose('sk-1', listed, marks)
        message = str(ctx.exception)
        self.assertIn('docket question new --ticket sk-1', message)
        self.assertIn(
            "hold only sk-1: docket hold sk-1 --reason 'Waiting on model choice' --waits-on '<question-id>'",
            message,
        )

    def test_agy_quota_menu_and_empty_editor_detection(self):
        quota_menu = (
            'Individual quota reached. Resets in 4 hours.\n'
            '> Upgrade\n'
            '  Buy top-up credits\n'
            '  Switch model\n'
            '  Not now\n'
            '? for shortcuts                                  auto · Gemini 4 Neon · medium\n'
        )
        quota_menu_in_rules = (
            '──────────\n'
            'Individual quota reached. Resets in 4 hours.\n'
            '> Upgrade\n'
            '  Buy top-up credits\n'
            '  Switch model\n'
            '  Not now\n'
            '──────────\n'
            '? for shortcuts                                  auto · Gemini 4 Neon · medium\n'
        )
        empty_editor = (
            'All tests passed.\n'
            '──────────\n'
            '> Auto mode: edits & safe commands auto-approved (shift+tab to cycle)\n'
            '──────────\n'
            '? for shortcuts                                  auto · Gemini 4 Neon · medium\n'
        )
        empty_after_escape = (
            'Individual quota reached. Resets in 4 hours.\n'
            '──────────\n'
            '> Auto mode: edits & safe commands auto-approved (shift+tab to cycle)\n'
            '──────────\n'
            '? for shortcuts                                  auto · Gemini 4 Neon · medium\n'
        )
        draft_editor = (
            '──────────\n'
            '> /upgrade\n'
            '──────────\n'
            '? for shortcuts                                  auto · Gemini 4 Neon · medium\n'
        )
        self.assertTrue(fb.agy_quota_menu(quota_menu))
        self.assertTrue(fb.agy_quota_menu(quota_menu_in_rules))
        self.assertFalse(fb.agy_quota_menu(empty_editor))
        self.assertFalse(fb.agy_quota_menu(empty_after_escape))

        self.assertFalse(fb.agy_editor_empty(quota_menu))
        self.assertFalse(fb.agy_editor_empty(quota_menu_in_rules))
        self.assertTrue(fb.agy_editor_empty(empty_editor))
        self.assertTrue(fb.agy_editor_empty(empty_after_escape))
        self.assertFalse(fb.agy_editor_empty(draft_editor))

    def test_agy_screen_and_refusal_recognize_quota_menu(self):
        model_map = {'gemini-4-neon-medium': 'Gemini 4 Neon (Medium)'}
        views = [
            (
                'Individual quota reached. Resets in 4 hours.\n'
                '> Upgrade\n'
                '  Buy top-up credits\n'
                '  Switch model\n'
                '  Not now\n'
                '? for shortcuts                                  auto · Gemini 4 Neon · medium\n',
                'Individual quota reached. Resets in 4 hours.',
            ),
            (
                '──────────\n'
                'Individual quota reached. Resets in 2h 30m.\n'
                '> Upgrade\n'
                '  Buy top-up credits\n'
                '  Switch model\n'
                '  Not now\n'
                '──────────\n'
                '? for shortcuts                                  auto · Gemini 4 Neon · medium\n',
                'Individual quota reached. Resets in 2h 30m.',
            ),
            (
                'Individual quota reached\n'
                'Resets in 4 hours\n'
                '> Upgrade\n'
                '  Buy top-up credits\n'
                '  Switch model\n'
                '  Not now\n'
                '? for shortcuts                                  auto · Gemini 4 Neon · medium\n',
                'Individual quota reached Resets in 4 hours',
            ),
        ]
        for view, expected in views:
            with self.subTest(expected=expected):
                with patch.object(fb.subprocess, 'check_output', return_value=view):
                    spec, body = fb.agy_screen('t9', model_map)
                self.assertEqual(spec, 'agy:gemini-4-neon-medium')
                error = fb.refusal(body)
                self.assertEqual(error, expected)
                self.assertIsNotNone(fb.reset_time(error))

        with self.assertRaises(ValueError):
            fb.refusal(['Example output:', 'Individual quota reached. Resets in 4 hours.'])

    def test_agy_screen_parses_footer_and_error(self):
        view = (
            'Error: 429 usage limit reached\n'
            '──────────\n'
            '> Auto mode: edits & safe commands auto-approved (shift+tab to cycle)\n'
            '──────────\n'
            '? for shortcuts                                  auto · Gemini 4 Neon · medium\n'
        )
        model_map = {
            'gemini-4-neon-medium': 'Gemini 4 Neon (Medium)',
            'gemini-4-neon-low': 'Gemini 4 Neon (Low)',
        }
        with patch.object(fb.subprocess, 'check_output', return_value=view):
            spec, body = fb.agy_screen('t9', model_map)
        self.assertEqual(spec, 'agy:gemini-4-neon-medium')
        self.assertEqual(fb.refusal(body), 'Error: 429 usage limit reached')

    def test_limit_hold_model_parses_and_canonicalizes_prefix(self):
        self.assertEqual(
            fb.limit_hold_model('limit:google-ai-ultra/gemini-4-neon'),
            'google-ai-ultra/gemini-4-neon',
        )
        self.assertEqual(
            fb.limit_hold_model('limit:google-ai-ultra/gemini-4-neon Waiting for reset'),
            'google-ai-ultra/gemini-4-neon',
        )
        self.assertEqual(
            fb.limit_hold_model('limit:pi:provider/model:tag Waiting for reset'),
            'provider/model:tag',
        )
        self.assertEqual(
            fb.limit_hold_model('limit:agy:gemini-4-neon-medium Waiting for reset'),
            'agy:gemini-4-neon-medium',
        )
        for non_limit in (
            None,
            '',
            'Waiting on limit:google-ai-ultra/gemini-4-neon',
            'limit:',
            'limit: google-ai-ultra/gemini-4-neon',
            'limit:not-a-model',
            'limit:agy:',
            'limit:agy:bad/slash',
        ):
            with self.subTest(non_limit=non_limit):
                self.assertIsNone(fb.limit_hold_model(non_limit))

    def test_update_accepts_explicit_until_timestamp(self):
        future = '2099-01-01T12:00:00Z'
        marks = fb.update('google-ai-ultra/gemini-4-neon', 'Manual limit', until=future)
        self.assertEqual(marks['google-ai-ultra/gemini-4-neon']['until'], '2099-01-01T12:00:00+00:00')
        self.assertEqual(marks['google-ai-ultra/gemini-4-neon']['reason'], 'Manual limit')
        self.assertIn('google-ai-ultra/gemini-4-neon', fb.limits())
        with self.assertRaises(ValueError):
            fb.update('google-ai-ultra/gemini-4-neon', 'Manual limit', until='2099-01-01T12:00:00')

    def test_real_captured_agy_screen_is_refused_with_clock_reset(self):
        with patch.object(fb.subprocess, 'check_output', return_value=REAL_AGY_QUOTA_SCREEN):
            err = fb.startup_refusal('t9', {'state': 'blocked'})
        self.assertEqual(err, "\u26a0 You've reached your Google AI Ultra quota limit. Resets 3:32 PM.")
        until = datetime.fromisoformat(fb.reset_time(err)).astimezone()
        self.assertEqual((until.hour, until.minute), (15, 32))
        body = [l.strip() for l in REAL_AGY_QUOTA_SCREEN.splitlines() if l.strip()]
        self.assertEqual(fb.refusal(body[:body.index(next(l for l in body if l.startswith('────')))]), err)

    def test_startup_refusal_reads_native_error_or_screen(self):
        # Native error status returns immediately without reading screen.
        with patch.object(fb.subprocess, 'check_output', side_effect=AssertionError('should not read screen')):
            err = fb.startup_refusal('t9', {'state': 'error', 'msg': '429 monthly allowance exceeded'})
        self.assertEqual(err, 'Error: 429 monthly allowance exceeded')

        # Pi screen with rules, /bug hint, and footer.
        pi_view = (
            'Error: Codex error: The usage limit has been reached\n'
            'If this looks like a pi bug, use /bug to send a report to the developers.\n'
            '──────────\n'
            '──────────\n'
            '19K (1.8%)    gpt-6.3-astra • medium\n'
        )
        with patch.object(fb.subprocess, 'check_output', return_value=pi_view):
            self.assertEqual(
                fb.startup_refusal('t9', {'state': 'error'}),
                'Error: Codex error: The usage limit has been reached',
            )

        # Agy quota menu.
        agy_view = (
            'Individual quota reached. Resets in 4 hours.\n'
            '> Upgrade\n'
            '  Buy top-up credits\n'
            '  Switch model\n'
            '  Not now\n'
            '? for shortcuts                                  auto · Gemini 4 Neon · medium\n'
        )
        with patch.object(fb.subprocess, 'check_output', return_value=agy_view):
            self.assertEqual(
                fb.startup_refusal('t9', {'state': 'blocked'}),
                'Individual quota reached. Resets in 4 hours.',
            )

        # Bare error line without footer (process exited).
        with patch.object(fb.subprocess, 'check_output', return_value='Error: 429 Too Many Requests\n'):
            self.assertEqual(fb.startup_refusal('t9', {'state': 'done'}), 'Error: 429 Too Many Requests')

        # Non-limit error and quoted example return None.
        for view in (
            'Error: 401 authentication failure\nCurrent model: google-ai-ultra/gemini-4-neon\n',
            'Example:\nError: 429 Too Many Requests\nCurrent model: google-ai-ultra/gemini-4-neon\n',
        ):
            with patch.object(fb.subprocess, 'check_output', return_value=view):
                self.assertIsNone(fb.startup_refusal('t9', {'state': 'error', 'msg': '401 authentication failure'}))

        # Unreadable screen returns None.
        with patch.object(fb.subprocess, 'check_output', side_effect=fb.subprocess.CalledProcessError(3, 'hc')):
            self.assertIsNone(fb.startup_refusal('t9', {'state': 'idle'}))

    def test_house_reads_builder_fallback_complex_and_stuck_rule_from_factory(self):
        house = fb.house()
        self.assertEqual(house['builder'], 'anthropic/claude-haiku-5-5')
        self.assertEqual(house['fallback'], ['anthropic/claude-haiku-5-5', 'anthropic/claude-sonnet-5-5',
                                             'openai-codex/gpt-6.3-astra',
                                             'anthropic/claude-opus-5-5'])
        self.assertEqual(house['complex'], 'anthropic/claude-opus-5-5')
        self.assertEqual(house['stuck_after'], 3)
        self.assertEqual(fb.order(), house['fallback'])

    def test_house_follows_an_edited_builder_and_refuses_a_broken_factory(self):
        worker = self.factory / 'workers/builder/worker.md'
        worker.write_text(worker.read_text().replace('model: anthropic/claude-haiku-5-5',
                                                     'model: openai-codex/gpt-6.1-sol'))
        self.assertEqual(fb.house()['builder'], 'openai-codex/gpt-6.1-sol')
        manifest = self.factory / 'factory.yaml'
        manifest.write_text(re.sub(r'(?ms)^    complexSlice:\n.*?(?=^    stuckReview:)', '', manifest.read_text()))
        with self.assertRaisesRegex(ValueError, 'complexSlice'):
            fb.house()

    def test_house_refuses_factory_without_x_house_models_block(self):
        manifest = self.factory / 'factory.yaml'
        manifest.write_text(re.sub(r'(?ms)^x-house:\n.*\Z', '', manifest.read_text()))
        with self.assertRaisesRegex(ValueError, 'missing x-house.models block'):
            fb.house()

    def test_newest_fable_picks_highest_version_and_refuses_none(self):
        self.assertEqual(fb.newest_fable(['anthropic/claude-fable-5', 'anthropic/claude-fable-5-2',
                                          'anthropic/claude-fable-5-1', 'anthropic/claude-sonnet-5-5']),
                         'anthropic/claude-fable-5-2')
        with self.assertRaisesRegex(ValueError, 'no fable model'):
            fb.newest_fable(['anthropic/claude-sonnet-5-5'])


if __name__ == '__main__':
    unittest.main()
