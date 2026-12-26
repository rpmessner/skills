import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name('tilde_records.py')


class TildeRecordsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.repo = self.home / 'checkout'
        self.repo.mkdir()
        self.env = dict(os.environ, HOME=str(self.home), GIT_CONFIG_NOSYSTEM='1')
        self.git('init', '-q', '-b', 'main')
        for name, text in {
            'builds/a-1/loop.md': '- Worktree: ~/work\n',
            'builds/a-2/loop.md': '- Worktree: ~/work\n- Model: one\n',
            'builds/a-3/brief.md': 'plain\n',
            'builds/a-4/gate-fail-1.log': 'log ~/x\n',
            'notes/other.md': '~/x\n',
        }.items():
            self.write(name, text)
        self.git('add', '.')
        self.git('-c', 'user.name=T', '-c', 'user.email=t@example.org', 'commit', '-qm', 'records')

    def git(self, *args):
        return subprocess.run(['git', *args], cwd=self.repo, env=self.env, check=True,
                              capture_output=True, text=True).stdout

    def write(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def run_script(self, *args):
        result = subprocess.run([sys.executable, str(SCRIPT), '--repo', str(self.repo), *args],
                                env=self.env, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def dirty(self):
        self.write('builds/a-1/loop.md', f'- Worktree: {self.home}/work\n')                  # home only
        self.write('builds/a-2/loop.md', f'- Worktree: {self.home}/work\n- Model: two\n')      # also changed
        self.write('builds/a-3/brief.md', 'edited\n')                                           # no home
        self.write('builds/a-4/gate-fail-1.log', f'log {self.home}/x\n')                        # not a managed record
        self.write('notes/other.md', f'{self.home}/x\n')                                        # outside records

    def test_dry_run_counts_and_lists_without_writing(self):
        self.dirty()
        before = (self.repo / 'builds/a-1/loop.md').read_text()
        out = self.run_script()
        self.assertEqual((self.repo / 'builds/a-1/loop.md').read_text(), before)
        self.assertIn('rewrite: 1', out)
        self.assertIn('untouched: 2', out)
        self.assertIn('would rewrite builds/a-1/loop.md', out)
        for name in ('builds/a-2/loop.md', 'builds/a-3/brief.md'):
            self.assertIn(f'untouched {name}', out)
        self.assertNotIn('a-4', out)
        self.assertNotIn('notes/other.md', out)

    def test_apply_rewrites_only_files_whose_sole_difference_is_the_home_folder(self):
        self.dirty()
        out = self.run_script('--apply')
        self.assertIn('rewrote builds/a-1/loop.md', out)
        self.assertEqual((self.repo / 'builds/a-1/loop.md').read_text(), '- Worktree: ~/work\n')
        self.assertEqual((self.repo / 'builds/a-2/loop.md').read_text(),
                         f'- Worktree: {self.home}/work\n- Model: two\n')
        self.assertEqual((self.repo / 'builds/a-3/brief.md').read_text(), 'edited\n')
        self.assertEqual((self.repo / 'builds/a-4/gate-fail-1.log').read_text(), f'log {self.home}/x\n')
        self.assertEqual(self.git('diff', '--name-only').split(), [
            'builds/a-2/loop.md', 'builds/a-3/brief.md', 'builds/a-4/gate-fail-1.log', 'notes/other.md'])
        self.assertIn('rewrite: 0', self.run_script())


if __name__ == '__main__':
    unittest.main()
