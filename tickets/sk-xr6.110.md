---
id: sk-xr6.110
title: "Split the slowest skills test files so a full test pass takes about half the time"
type: task
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: ["sk-xr6.109"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 391: run_tests.py splits modules over 150 tests into every-Nth parts; a full dispatch pass dropped from 656 s to 388 s under load, same test count on both Pythons."
stage: "end"
---

## For you
Skills changes wait about half as long for their tests, so approved work merges sooner. Every test still runs on both Python versions.

## Why now
On 2026-12-25 seven finished skills changes queued behind one test pass at a time, about 23 to 28 minutes each. Only 1 of 15 build slots was in use, because docket's next tickets waited on two of those changes.

## Touches
- `skills/dispatch/scripts/run_tests.py`: split the largest test files into parts that run side by side, and review the default number of parallel jobs.
- `skills/dispatch/scripts/test_run_tests.py` or the runner's existing tests, and the runner's line in `AGENTS.md`.

## Leaves alone
- What the tests check, and which tests run.
- Both Python versions before a merge.
- One full pass at a time across the machine, and the re-test before each merge.

## How to check
- The runner reports the same number of tests before and after, on both Python versions.
- A test that fails in any part fails the run and is named.
- Three full passes in a row succeed while a docket test pass is also running.
- Record the time of a full pass before and after, with the machine's load.

## Risk or cost
Low to medium. Tests that quietly depend on running in order, or on timing, could fail now and then. More parallel jobs also means more load beside other builds.

## Visual change
No

## Details
Measured 2026-12-25 on a scratch clone of skills main (06b88431), 16 cores, nice 19, system Python only:

- Today `run_tests.py` starts one process per test file, 4 at a time (a quarter of the cores). `test_closeout` (378 tests) and `test_launch` (366 tests) each run as a single process. Near the end of a pass `test_closeout` runs alone, so spare jobs sit idle.
- Recorded gates in `builds/*/gates.json` that day: the main suite took about 9 to 13 minutes on system Python, then 8 to 11 minutes again on Python 3.9, one after the other.
- `test_closeout` alone, split in 4 parts: 179 s, all passed.
- The whole suite with `test_closeout` and `test_launch` split in 4 parts each, 8 jobs: 228 s, 1,294 tests, all passed. Load average rose from 9 to 17 with other test runs alongside. The parts add up to 1,664 s of run time.
- One run each, so treat the times as estimates. Python 3.9 and 4 jobs with split files were not measured.

Splitting by every Nth test was enough for the trial. Parts should run as separate processes, as modules do today, with the per-module timeout applied to each part.

The other fixed cost in a pass is about 5 minutes: `verify-factory-stage-log/mutants.py` (about 1 minute) and `verify-merge-approval/check.py` (3 to 5 minutes). Running those beside the suites is a possible later step.

Follows sk-f6d, which made files run in parallel. sk-xr6.109 changes the order of the queue; this shortens each turn.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
