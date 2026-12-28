"""Every script importing house_toml must start under `python -I` through a symlink."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
IMPORTERS = {
    'skills/devserve/scripts/devserve': ['--help'],
    'scripts/check.py': [],
    'scripts/sync.py': ['--help'],
}


class IsolatedImportTest(unittest.TestCase):
    def test_importers_are_listed(self):
        found = set()
        for folder in ('scripts', 'skills/dispatch/scripts', 'skills/devserve/scripts'):
            for path in (ROOT / folder).iterdir():
                if (path.is_file() and not path.is_symlink() and not path.name.startswith('test_')
                        and path.name != 'house_toml.py'
                        and 'import house_toml' in path.read_text(errors='ignore')):
                    found.add(str(path.relative_to(ROOT)))
        self.assertEqual(found, set(IMPORTERS))

    def test_scripts_start_in_isolated_mode_through_a_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name, args in IMPORTERS.items():
                with self.subTest(script=name):
                    script = ROOT / name
                    link = Path(tmp) / name.replace('/', '_')
                    link.symlink_to(script.parent, target_is_directory=True)
                    result = subprocess.run([sys.executable, '-I', str(link / script.name), *args],
                                            cwd=tmp, capture_output=True, text=True, timeout=60)
                    self.assertNotIn('house_toml', result.stderr)
                    self.assertNotIn('ModuleNotFoundError', result.stderr)


if __name__ == '__main__':
    unittest.main()
