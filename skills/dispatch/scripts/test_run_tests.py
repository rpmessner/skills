import io
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import run_tests

SCRIPT = Path(__file__).resolve().parent / 'run_tests.py'


class RunTestsTest(unittest.TestCase):
    def folder(self, modules):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        for name, body in modules.items():
            (Path(directory.name) / name).write_text(body)
        return directory.name

    def run_script(self, start, *extra):
        return subprocess.run([sys.executable, str(SCRIPT), '-s', start, *extra],
                              capture_output=True, text=True)

    def test_runs_every_test_module_and_counts_tests(self):
        start = self.folder({
            'test_a.py': 'import unittest\nclass A(unittest.TestCase):\n    def test_1(self): pass\n    def test_2(self): pass\n',
            'test_b.py': 'import unittest\nclass B(unittest.TestCase):\n    def test_1(self): pass\n',
            'helper.py': 'raise SystemExit("helpers are not test modules")\n',
        })
        done = self.run_script(start)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn('Ran 3 tests', done.stdout)
        self.assertIn('OK', done.stdout)

    def test_failing_module_fails_the_run_and_shows_its_output(self):
        start = self.folder({
            'test_good.py': 'import unittest\nclass G(unittest.TestCase):\n    def test_ok(self): pass\n',
            'test_bad.py': 'import unittest\nclass B(unittest.TestCase):\n    def test_no(self): assert False, "marker-from-bad"\n',
        })
        done = self.run_script(start)
        self.assertEqual(done.returncode, 1)
        self.assertIn('FAILED', done.stdout)
        self.assertIn('test_bad', done.stdout)
        self.assertIn('marker-from-bad', done.stdout)

    def test_import_error_fails_the_run(self):
        start = self.folder({'test_broken.py': 'import no_such_module_sk_f6d\n'})
        done = self.run_script(start)
        self.assertEqual(done.returncode, 1)
        self.assertIn('no_such_module_sk_f6d', done.stdout)

    def test_no_test_modules_is_an_error(self):
        start = self.folder({'helper.py': 'x = 1\n'})
        done = self.run_script(start)
        self.assertEqual(done.returncode, 1)
        self.assertIn('no test modules', done.stderr)

    def test_default_jobs_is_a_quarter_of_cores_and_at_least_one(self):
        self.assertEqual(run_tests.default_jobs(16), 4)
        self.assertEqual(run_tests.default_jobs(3), 1)
        self.assertEqual(run_tests.default_jobs(None), 1)

    def test_largest_module_starts_first(self):
        start = self.folder({
            'test_small.py': 'import unittest\n',
            'test_large.py': 'import unittest\n' + '# padding\n' * 500,
        })
        self.assertEqual(run_tests.modules(start), ['test_large', 'test_small'])

    def test_hung_module_fails_by_name_at_the_timeout(self):
        start = self.folder({
            'test_ok.py': 'import unittest\nclass A(unittest.TestCase):\n    def test_1(self): pass\n',
            'test_hang.py': 'import subprocess, time, unittest\nsubprocess.Popen(["sleep", "60"])\nclass H(unittest.TestCase):\n    def test_hang(self): time.sleep(60)\n',
        })
        began = time.monotonic()
        done = self.run_script(start, '--timeout', '2')
        self.assertLess(time.monotonic() - began, 30)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn('test_hang', done.stdout)
        self.assertIn('timed out after 2s', done.stdout)
        self.assertIn('FAILED: test_hang', done.stdout)

    def test_default_timeout_is_generous_enough_for_test_closeout(self):
        self.assertEqual(run_tests.DEFAULT_TIMEOUT, 1800)

    def test_timeout_must_be_positive(self):
        start = self.folder({'test_a.py': 'import unittest\n'})
        done = self.run_script(start, '--timeout', '0')
        self.assertEqual(done.returncode, 2)

    def test_jobs_flag_is_accepted(self):
        start = self.folder({'test_a.py': 'import unittest\nclass A(unittest.TestCase):\n    def test_1(self): pass\n'})
        done = self.run_script(start, '-j', '1')
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


    def many(self, count, extra=''):
        body = 'import unittest\nclass M(unittest.TestCase):\n'
        body += ''.join(f'    def test_{n:03d}(self): pass\n' for n in range(count))
        return body + extra

    def test_parts_for_splits_only_modules_over_the_threshold(self):
        self.assertEqual(run_tests.parts_for(run_tests.SPLIT_OVER), 1)
        self.assertEqual(run_tests.parts_for(run_tests.SPLIT_OVER + 1), 2)
        self.assertEqual(run_tests.parts_for(378), 4)
        self.assertEqual(run_tests.parts_for(366), 4)
        self.assertEqual(run_tests.parts_for(0), 1)

    def test_large_module_runs_as_parts_whose_counts_add_up(self):
        count = run_tests.SPLIT_OVER + 7
        start = self.folder({'test_big.py': self.many(count), 'test_small.py': self.many(3)})
        done = self.run_script(start)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn(f'Ran {count + 3} tests', done.stdout)
        self.assertIn('in 3 processes', done.stdout)

    def test_every_test_runs_in_exactly_one_part(self):
        start = self.folder({'test_big.py': self.many(11)})
        seen = []
        for part in range(3):
            done = subprocess.run([sys.executable, str(SCRIPT), '--run-part', 'test_big', f'{part}/3', '-v'],
                                  cwd=start, capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            seen += re.findall(r'(test_\d+) \(', done.stderr)
        self.assertEqual(sorted(seen), [f'test_{n:03d}' for n in range(11)])

    def test_failing_test_in_a_part_names_module_part_and_test(self):
        count = run_tests.SPLIT_OVER + 5
        extra = '    def test_zzz_broken(self): assert False, "marker-from-part"\n'
        start = self.folder({'test_big.py': self.many(count, extra)})
        done = self.run_script(start)
        self.assertEqual(done.returncode, 1)
        self.assertRegex(done.stdout, r'===== test_big part [12]/2 =====')
        self.assertIn('test_zzz_broken', done.stdout)
        self.assertIn('marker-from-part', done.stdout)
        self.assertRegex(done.stdout, r'FAILED: test_big part [12]/2')

    def test_hung_part_fails_by_module_and_part(self):
        count = run_tests.SPLIT_OVER + 2
        extra = '    def test_hang(self):\n        import time; time.sleep(60)\n'
        start = self.folder({'test_big.py': self.many(count, extra)})
        done = self.run_script(start, '--timeout', '3')
        self.assertEqual(done.returncode, 1)
        self.assertRegex(done.stdout, r'test_big part [12]/2: timed out after 3s')


if __name__ == '__main__':
    unittest.main()
