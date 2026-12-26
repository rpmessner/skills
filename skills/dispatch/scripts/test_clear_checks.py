import importlib.util
import os
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location('sync_main_checks', HERE / 'sync-main.py')
sync_main = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sync_main)
import clear_checks

NOW = datetime(2026, 12, 25, tzinfo=timezone.utc)


def ago(days):
    return (NOW - timedelta(days=days)).date().isoformat()


class IgnoreTest(unittest.TestCase):
    def test_check_results_are_not_managed_records(self):
        for name in ('gates.json', 'gate-fail-1.log', 'gate-fail-12.log'):
            self.assertFalse(sync_main.managed(Path('builds/sk-x') / name), name)
        for name in ('brief.md', 'report.md', 'review.md', 'pr.md', 'loop.md'):
            self.assertTrue(sync_main.managed(Path('builds/sk-x') / name), name)

    def test_repo_ignores_check_results_but_not_documents(self):
        def ignored(name):
            return subprocess.run(['git', '-C', str(ROOT), 'check-ignore', '-q', '--no-index', name]).returncode == 0
        self.assertTrue(ignored('builds/sk-new/gates.json'))
        self.assertTrue(ignored('builds/sk-new/gate-fail-3.log'))
        for name in ('brief.md', 'report.md', 'review.md', 'pr.md', 'loop.md', 'report-r2.md'):
            self.assertFalse(ignored('builds/sk-new/' + name), name)


class ClearTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name).resolve()
        env = dict(os.environ, GIT_CONFIG_NOSYSTEM='1')
        self.git = lambda *a: subprocess.run(['git', '-C', str(self.repo), *a], env=env, check=True,
                                             capture_output=True, text=True).stdout
        self.git('init', '-q', '-b', 'main')
        (self.repo / '.gitignore').write_text('builds/*/gates.json\nbuilds/*/gate-fail-*.log\n')
        self.git('add', '.')
        self.git('-c', 'user.name=T', '-c', 'user.email=t@e.org', 'commit', '-qm', 'init')

    def build(self, ticket, *, age=30):
        folder = self.repo / 'builds' / ticket
        folder.mkdir(parents=True)
        (folder / 'report.md').write_text('report\n')
        for name in ('gates.json', 'gate-fail-1.log'):
            path = folder / name
            path.write_text('x\n')
            stamp = (NOW - timedelta(days=age)).timestamp()
            os.utime(path, (stamp, stamp))
        return folder

    def clear(self, tickets, prs, apply=True):
        return clear_checks.run(self.repo, apply=apply, now=NOW, tickets=lambda t: tickets.get(t),
                                pulls=lambda: prs)

    def merged(self, ticket, days):
        return [{'headRefName': f'feat/{ticket}-x', 'state': 'MERGED',
                 'mergedAt': f'{ago(days)}T00:00:00Z'}]

    def test_clears_closed_merged_old_and_keeps_documents(self):
        folder = self.build('sk-a')
        cleared = self.clear({'sk-a': {'status': 'closed', 'closed': ago(20)}}, self.merged('sk-a', 20))
        self.assertEqual(sorted(p.name for p in cleared), ['gate-fail-1.log', 'gates.json'])
        self.assertEqual(sorted(p.name for p in folder.iterdir()), ['report.md'])

    def test_dry_run_removes_nothing(self):
        folder = self.build('sk-a')
        self.clear({'sk-a': {'status': 'closed', 'closed': ago(20)}}, self.merged('sk-a', 20), apply=False)
        self.assertTrue((folder / 'gates.json').exists())

    def test_open_ticket_is_never_cleared(self):
        folder = self.build('sk-a', age=400)
        self.assertEqual(self.clear({'sk-a': {'status': 'in_progress', 'closed': None}},
                                    self.merged('sk-a', 400)), [])
        self.assertTrue((folder / 'gates.json').exists())

    def test_unmerged_or_missing_pull_request_keeps_files(self):
        folder = self.build('sk-a')
        tickets = {'sk-a': {'status': 'closed', 'closed': ago(30)}}
        self.assertEqual(self.clear(tickets, [{'headRefName': 'feat/sk-a-x', 'state': 'OPEN', 'mergedAt': None}]), [])
        self.assertEqual(self.clear(tickets, []), [])
        mixed = self.merged('sk-a', 30) + [{'headRefName': 'feat/sk-a-y', 'state': 'OPEN', 'mergedAt': None}]
        self.assertEqual(self.clear(tickets, mixed), [])
        self.assertTrue((folder / 'gates.json').exists())

    def test_waits_fourteen_days_after_close_and_merge(self):
        folder = self.build('sk-a')
        tickets = {'sk-a': {'status': 'closed', 'closed': ago(13)}}
        self.assertEqual(self.clear(tickets, self.merged('sk-a', 13)), [])
        self.assertEqual(self.clear({'sk-a': {'status': 'closed', 'closed': ago(30)}}, self.merged('sk-a', 13)), [])
        self.assertTrue((folder / 'gates.json').exists())
        self.assertEqual(len(self.clear({'sk-a': {'status': 'closed', 'closed': ago(14)}},
                                        self.merged('sk-a', 14))), 2)

    def test_fresh_files_are_kept_even_when_ticket_is_old(self):
        folder = self.build('sk-a', age=1)  # re-run recently
        self.assertEqual(self.clear({'sk-a': {'status': 'closed', 'closed': ago(30)}}, self.merged('sk-a', 30)), [])
        self.assertTrue((folder / 'gates.json').exists())

    def test_tracked_history_is_left_alone(self):
        folder = self.build('sk-a')
        self.git('add', '-f', 'builds/sk-a/gates.json')
        self.git('-c', 'user.name=T', '-c', 'user.email=t@e.org', 'commit', '-qm', 'old')
        cleared = self.clear({'sk-a': {'status': 'closed', 'closed': ago(20)}}, self.merged('sk-a', 20))
        self.assertEqual([p.name for p in cleared], ['gate-fail-1.log'])
        self.assertTrue((folder / 'gates.json').exists())
        self.assertNotIn('gate', self.git('status', '--porcelain'))

    def test_unknown_ticket_is_kept(self):
        folder = self.build('sk-zz')
        self.assertEqual(self.clear({}, self.merged('sk-zz', 30)), [])
        self.assertTrue((folder / 'gates.json').exists())

    def test_ticket_id_match_is_exact(self):
        folder = self.build('sk-a')
        prs = [{'headRefName': 'feat/sk-a2-x', 'state': 'MERGED', 'mergedAt': f'{ago(30)}T00:00:00Z'}]
        self.assertEqual(self.clear({'sk-a': {'status': 'closed', 'closed': ago(30)}}, prs), [])
        self.assertTrue((folder / 'gates.json').exists())

    def test_symlinked_check_file_is_not_followed(self):
        folder = self.build('sk-a')
        outside = self.repo.parent / 'outside-keep.txt'
        outside.write_text('keep')
        self.addCleanup(lambda: outside.unlink(missing_ok=True))
        (folder / 'gates.json').unlink()
        (folder / 'gates.json').symlink_to(outside)
        self.clear({'sk-a': {'status': 'closed', 'closed': ago(20)}}, self.merged('sk-a', 20))
        self.assertEqual(outside.read_text(), 'keep')


if __name__ == '__main__':
    unittest.main()
