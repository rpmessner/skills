---
id: sk-xr6.111
title: "test_coordinator_start's 10-second subprocess timeout fails under load"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged PR 392: coordinator-start's hang tests use their own 5 s deadline with a 60 s backstop instead of racing a 10 s timeout."
stage: "end"
---

## For you
A busy machine no longer fails an unrelated pull request's tests on a 10-second timeout in `test_coordinator_start`.

## Why now
On 2026-12-25 PR 382's regate (sk-04s.1, a protected-paths change) failed: `test_issue_deadline_after_run_reports_address` timed out its `coordinator-start --issue demo-task --headless --json` subprocess after 10 seconds. Load average was about 10 to 11 from a parallel test-split build. A rerun cost another full test pass, 20 to 60 minutes, on the queue that holds docket-n0r.3.

## Touches
- `skills/dispatch/scripts/test_coordinator_start.py` → `launch()` uses `timeout=10 if '--issue' in args`. Make the wait depend on what the test checks (a deadline it controls, or a fake clock), not on wall time under load, or raise it well above the slowest observed run.

## Leaves alone
What `coordinator-start` does.

## How to check
- The test passes three times in a row with `stress`-like load beside it (for example a parallel `run_tests.py` pass).
- It still fails when `coordinator-start` really hangs.

## Risk or cost
Small.

## Visual change
No
