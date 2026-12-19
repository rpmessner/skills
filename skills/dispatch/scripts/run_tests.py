#!/usr/bin/env python3
"""Run a folder's test modules in parallel: one `python -m unittest <module>` per module.

Replaces `python -m unittest discover -s <folder>` as the dispatch suite gate. Modules are
discovered with unittest's default pattern (test*.py, not recursive). Each runs in its own
process in the folder, so tests see the same import path as discovery. Parallel jobs default
to a quarter of the cores, the house cap for a machine shared with other builds.

Usage: run_tests.py [-s FOLDER] [-j JOBS]
"""
import argparse
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAN = re.compile(r'^Ran (\d+) tests? in ', re.MULTILINE)


def default_jobs(cpus):
    return max(1, (cpus or 1) // 4)


def modules(start):
    """Largest files first: the slow modules start early and the short ones fill the gaps."""
    files = [path for path in Path(start).glob('test*.py') if path.is_file()]
    return [path.stem for path in sorted(files, key=lambda path: (-path.stat().st_size, path.name))]


def run_module(start, name):
    proc = subprocess.run([sys.executable, '-m', 'unittest', name], cwd=start,
                          capture_output=True, text=True)
    return name, proc.returncode, proc.stdout + proc.stderr


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('-s', '--start', default='.', help='folder holding the test*.py modules')
    parser.add_argument('-j', '--jobs', type=int, default=default_jobs(os.cpu_count()),
                        help='parallel test processes (default: a quarter of the cores)')
    args = parser.parse_args(argv)
    if args.jobs < 1:
        parser.error('--jobs must be at least 1')
    names = modules(args.start)
    if not names:
        print(f'no test modules in {args.start}', file=sys.stderr)
        return 1
    began = time.monotonic()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(lambda name: run_module(args.start, name), names))
    seconds = time.monotonic() - began
    failed = [(name, output) for name, code, output in results if code]
    for name, output in failed:
        print(f'===== {name} =====')
        print(output.rstrip())
    ran = sum(int(count) for _, _, output in results for count in RAN.findall(output))
    print(f'Ran {ran} tests in {seconds:.1f}s across {len(names)} modules, {args.jobs} jobs')
    if failed:
        print('FAILED: ' + ', '.join(name for name, _ in failed))
        return 1
    print('OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
