---
id: sk-xr6.118
title: "Timing tests in the gates pass under heavy load"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-26
close_reason: "Merged in PR 402: timing tests in the gates pass under load"
stage: "end"
---

## For you
Merges stop waiting on reruns when the machine is busy: a slow machine no longer fails a gate that would pass on a quiet one.

## Why now
On 2026-12-26 at load average 30 to 58, gates failed with no code at fault and passed on rerun: PR 386's regate (test_gate_timeout_kills_process_group: child.pid not yet written), sk-04s.11, sk-04s.12 and sk-xr6.115 (10 to 20 second subprocess timeouts in test_closeout and test_launch), and earlier test_gate_wait_does_not_spend_execution_timeout and test_gate_timeout_sigkills_stubborn_group. Each rerun costs 20 to 35 minutes of a serial merge queue.

## Touches
- test_closeout.py and test_launch.py: tests that race a child process wait for a file or event with a deadline instead of a fixed sleep; subprocess timeouts in tests scale with an env factor or become generous.

## Leaves alone
- Product timeouts in closeout.py and launch.py.

## How to check
Run the dispatch suite under artificial load (for example stress on every core) and it passes; the named tests no longer fail on rerun loops.

## Risk or cost
Small; tests only.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: 2026-12-26 18:30: PR 386's second regate failed test_gate_times_out_during_check_after_acquisition at load average 53 (builds/sk-xr6.108/gate-fail-2.log).
- 2026-12-26 user: [instruction 888399896a5e] The owner accepted sk-q-eabb990ecba88ece: put sk-xr6.118 at the front of the skills merge queue. Let the PR 396 regate that is running finish and merge first. Then publish and merge sk-xr6.118, with whatever approval it needs under the usual rules, before PR 398 and the other finished builds. PR 398 keeps its place right after it. Every merge still gets its full gate. Afterwards, note here whether the next regates pass the first time.
- 2026-12-26 user: [instruction 888399896a5e acting] PR 396 regate running; sk-xr6.118 publishes next, then PR 398
- 2026-12-26 user: Instruction 888399896a5e follow-up: the first full gate run after PR 402 merged (PR 398 / sk-4v2.2 republish on base 0f939785) passed all eight gates first time.
- 2026-12-26 user: Regate follow-up: sk-04s.7's publish failed gate 5 on a real test fixture gap (contract fixture lacked started_by), not on timing. No load flake seen so far.
- 2026-12-27 user: Regate follow-up: sk-04s.8's regate on bc0aa6f7 passed first time.
- 2026-12-27 user: Regate follow-up: sk-04s.10's regate on d19d9d92 passed first time.
