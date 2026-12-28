import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LinkCLI(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name) / 'home'
        self.folder = self.home / '.config/docket/consumer-contract'
        self.env = {**os.environ, 'HOME': str(self.home), 'XDG_CONFIG_HOME': str(self.home / '.config'), 'PATH': ''}

    def link(self, *args):
        return subprocess.run([sys.executable, ROOT / 'scripts/link.py', *args],
                              env=self.env, capture_output=True, text=True)

    def test_apply_links_dispatch_without_docket_or_contract_writes(self):
        self.folder.mkdir(parents=True)
        guard = self.folder / 'guard-hook.json'
        guard.write_text('{"version":99}\n')
        result = self.link('--apply')
        self.assertEqual(result.returncode, 0, result.stderr)
        for harness in ('.agents', '.claude'):
            link = self.home / harness / 'skills/dispatch'
            self.assertTrue(link.is_symlink(), f'missing skill link at {link}')
            self.assertEqual(link.resolve(), ROOT / 'skills/dispatch')
        self.assertFalse((self.folder / 'launcher.json').exists())
        self.assertEqual(guard.read_text(), '{"version":99}\n')

    def test_dry_run_only_reports(self):
        result = self.link()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(' (dry run; pass --apply)', result.stdout)
        self.assertIn('/skills/dispatch -> ', result.stdout)
        self.assertFalse(self.home.exists())


if __name__ == '__main__':
    unittest.main()
