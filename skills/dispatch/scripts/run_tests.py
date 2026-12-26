#!/usr/bin/env python3
"""Run a folder's test modules in parallel: one `python -m unittest <module>` per module.

Replaces `python -m unittest discover -s <folder>` as the dispatch suite gate. Modules are
discovered with unittest's default pattern (test*.py, not recursive). Each runs in its own
process in the folder, so tests see the same import path as discovery. Parallel jobs default
to a quarter of the cores, the house cap for a machine shared with other builds.

A module with more than SPLIT_OVER tests (counted from its source, so new large modules split
without a list) runs as parts of about PART_SIZE tests: part i of N runs every Nth test starting
at i, as its own process with its own timeout. The parts add up to the module's tests.

A module or part still running after its timeout is killed with its whole process group and
fails the run by name (a part as "module part i/N"). The default is generous enough for
test_closeout under load.

Usage: run_tests.py [-s FOLDER] [-j JOBS] [--timeout SECONDS]
"""
import argparse
import os
import re
import signal
import subprocess
import sys
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAN = re.compile(r'^Ran (\d+) tests? in ', re.MULTILINE)
DEFAULT_TIMEOUT = 1800  # seconds per module or part
SPLIT_OVER = 150  # tests: a module above this splits. Only the two slowest modules clear it; the next has 98.
PART_SIZE = 100  # tests per part: 378 and 366 tests become 4 parts each, the shape measured in sk-xr6.110
TEST_DEF = re.compile(r'^\s*(?:async\s+)?def test', re.MULTILINE)


def default_jobs(cpus):
    return max(1, (cpus or 1) // 4)


def modules(start):
    """Largest files first: the slow modules start early and the short ones fill the gaps."""
    files = [path for path in Path(start).glob('test*.py') if path.is_file()]
    return [path.stem for path in sorted(files, key=lambda path: (-path.stat().st_size, path.name))]


def parts_for(count):
    """Processes a module of `count` tests runs as."""
    return 1 if count <= SPLIT_OVER else -(-count // PART_SIZE)


def jobs(start):
    """(module, part, parts) per process, the biggest parts first so the long ones start early."""
    work = []
    for name in modules(start):
        count = len(TEST_DEF.findall((Path(start) / f'{name}.py').read_text(errors='replace')))
        parts = parts_for(count)
        work += [(name, part, parts) for part in range(parts)]
    return work


def label(name, part, parts):
    return name if parts == 1 else f'{name} part {part + 1}/{parts}'


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


def run_part(name, part, parts, argv):
    """Child mode: run every `parts`th test of `name` starting at `part`, as unittest would."""
    sys.path.insert(0, os.getcwd())
    tests = list(flatten(unittest.defaultTestLoader.loadTestsFromName(name)))
    suite = unittest.TestSuite(tests[part::parts])
    result = unittest.TextTestRunner(verbosity=2 if '-v' in argv else 1).run(suite)
    return 0 if result.wasSuccessful() else 1


def run_module(start, job, timeout):
    """Return (label, exit code, output); the exit code is None when it timed out."""
    name, part, parts = job
    name_label = label(*job)
    cmd = [sys.executable, '-m', 'unittest', name] if parts == 1 else \
        [sys.executable, str(Path(__file__).resolve()), '--run-part', name, f'{part}/{parts}']
    proc = subprocess.Popen(cmd, cwd=start,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                            start_new_session=True)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)  # the module's own children must not outlive it
        except ProcessLookupError:
            pass
        out, err = proc.communicate()
        return name_label, None, out + err + f'\n{name_label}: timed out after {timeout:g}s\n'
    return name_label, proc.returncode, out + err


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['--run-part']:
        part, parts = argv[2].split('/')
        return run_part(argv[1], int(part), int(parts), argv[3:])
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('-s', '--start', default='.', help='folder holding the test*.py modules')
    parser.add_argument('-j', '--jobs', type=int, default=default_jobs(os.cpu_count()),
                        help='parallel test processes (default: a quarter of the cores)')
    parser.add_argument('--timeout', type=float, default=DEFAULT_TIMEOUT,
                        help=f'seconds per module before it is killed and fails (default: {DEFAULT_TIMEOUT})')
    args = parser.parse_args(argv)
    if args.jobs < 1:
        parser.error('--jobs must be at least 1')
    if not args.timeout > 0:
        parser.error('--timeout must be a positive number of seconds')
    work = jobs(args.start)
    if not work:
        print(f'no test modules in {args.start}', file=sys.stderr)
        return 1
    began = time.monotonic()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(lambda job: run_module(args.start, job, args.timeout), work))
    seconds = time.monotonic() - began
    failed = [(name, output) for name, code, output in results if code != 0]
    for name, output in failed:
        print(f'===== {name} =====')
        print(output.rstrip())
    ran = sum(int(count) for _, _, output in results for count in RAN.findall(output))
    print(f'Ran {ran} tests in {seconds:.1f}s across {len({job[0] for job in work})} modules in {len(work)} processes, {args.jobs} jobs')
    if failed:
        print('FAILED: ' + ', '.join(name for name, _ in failed))
        return 1
    print('OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
