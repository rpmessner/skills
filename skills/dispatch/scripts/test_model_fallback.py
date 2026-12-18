import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import model_fallback as fb


class ModelFallbackTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.state = Path(temp.name) / 'dispatch'
        patcher = patch.object(fb, 'STATE', self.state)
        patcher.start()
        self.addCleanup(patcher.stop)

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
        (self.state / 'fallback').write_text(
            'agy:gemini-4-neon-medium\n'
            'google-ai-ultra/gemini-4-neon\n'
            'openai-codex/gpt-6.3-astra\n'
        )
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


if __name__ == '__main__':
    unittest.main()
