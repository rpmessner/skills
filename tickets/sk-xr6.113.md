---
id: sk-xr6.113
title: "go-state tests read the real /tmp's fill level"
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
close_reason: "Merged in PR 400: go-state tests pin GO_STATE_TMP_WARN_FRACTION so the host /tmp fill level cannot change the board"
stage: "end"
---

## For you
The dispatch test suite stops failing whenever /tmp happens to be over 70% full on the machine running it.

## Why now
On 2026-12-26 PR 395's regate failed 11 test_go_state tests, and plain main failed 59, because a docket trial filled /tmp to 72%. go-state.py's tmp_pressure reads the real /tmp (`TMP = Path('/tmp')`, line 515), and any warning turns the board into `work`, so every test expecting an empty board (exit 4) got exit 0.

## Touches
- `skills/dispatch/scripts/go-state.py`: how the /tmp check finds its folder or threshold
- `test_go_state.py`: the subprocess runs pin it so the host doesn't matter

## Leaves alone
- The /tmp warning itself, and its own tests (they already pass a root and fraction)

## How to check
With /tmp over 70% full (or the threshold forced low on the real machine), `run_tests.py -s skills/dispatch/scripts` passes test_go_state; a dedicated test still sees the warning when it's asked for.

## Risk or cost
Small: one environment knob or injected root, tests only.

## Visual change
No
