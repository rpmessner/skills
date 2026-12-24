import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FAKE_DOCKET = runpy.run_path(str(ROOT / 'skills/dispatch/scripts/test_docket_contract.py'))['fake_docket']


class LinkCLI(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.env = FAKE_DOCKET(self.root)
        self.home = self.root / 'home'
        self.folder = self.home / '.config/docket/consumer-contract'

    def link(self, *args):
        return subprocess.run([sys.executable, ROOT / 'scripts/link.py', *args],
                              env=self.env, capture_output=True, text=True)

    def assert_dispatch_linked(self):
        for harness in ('.agents', '.claude'):
            link = self.home / harness / 'skills/dispatch'
            self.assertTrue(link.is_symlink(), f'missing skill link at {link}')
            self.assertEqual(link.resolve(), ROOT / 'skills/dispatch')

    def test_apply_links_dispatch_and_declares_v1_without_touching_guard(self):
        self.folder.mkdir(parents=True)
        guard = self.folder / 'guard-hook.json'
        guard.write_text('{"version":99}\n')
        result = self.link('--apply')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_dispatch_linked()
        declaration = self.folder / 'launcher.json'
        self.assertTrue(declaration.is_file(), f'missing {declaration}')
        executable = (ROOT / 'skills/dispatch/scripts/coordinator-start').resolve(strict=True)
        self.assertEqual(json.loads(declaration.read_text()),
                         {'version': 1, 'issue_chat': True, 'executable': str(executable)})
        self.assertEqual(guard.read_text(), '{"version":99}\n')
        self.assertFalse((self.root / 'xdg').exists())

    def test_dry_run_only_reports_even_with_incompatible_docket(self):
        self.env['TEST_DOCKET_CONTRACT'] = '{"version":2}'
        result = self.link()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(' (dry run; pass --apply)', result.stdout)
        self.assertIn('/skills/dispatch -> ', result.stdout)
        self.assertFalse(self.home.exists())
        self.assertFalse((self.root / 'xdg').exists())

    def test_incompatible_docket_still_links_and_leaves_previous_declaration(self):
        self.folder.mkdir(parents=True)
        launcher = self.folder / 'launcher.json'
        launcher.write_text('{"version":99}\n')
        contract = json.loads(self.env['TEST_DOCKET_CONTRACT'])
        contract['pickup_values'].append('unexpected_pickup')
        self.env['TEST_DOCKET_CONTRACT'] = json.dumps(contract)
        result = self.link('--apply')
        self.assertNotEqual(result.returncode, 0)
        self.assert_dispatch_linked()
        self.assertIn('link: launcher not declared: unknown pickup value(s): unexpected_pickup', result.stderr)
        self.assertEqual(launcher.read_text(), '{"version":99}\n')

    def test_missing_docket_still_links_without_declaring(self):
        empty_bin = self.root / 'empty-bin'
        empty_bin.mkdir()
        self.env['PATH'] = str(empty_bin)
        result = self.link('--apply')
        self.assertNotEqual(result.returncode, 0)
        self.assert_dispatch_linked()
        self.assertIn('link: launcher not declared: could not read docket contract --json', result.stderr)
        self.assertFalse(self.folder.exists())


if __name__ == '__main__':
    unittest.main()
