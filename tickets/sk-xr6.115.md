---
id: sk-xr6.115
title: "test_closeout's go-state runs ignore the host /tmp fill level too"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: ["sk-xr6.113"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 416: close-out tests ignore how full /tmp is"
stage: "end"
---

## For you
The close-out tests stop failing at random when /tmp is over 70% full, as the go-state tests already do after sk-xr6.113.

## Why now
sk-xr6.113 (PR 400) pins `GO_STATE_TMP_WARN_FRACTION` only in test_go_state. test_closeout runs go-state.py itself twice: `unreported()` near line 2321 and the publish gate in the next test near line 2352. On 2026-12-26 sk-xr6.114's first gate run failed `test_review_survives_failed_push_until_next_round` with `0 != 4`, while a docket trial held /tmp at 72%.

## Touches
- `skills/dispatch/scripts/test_closeout.py`: those go-state runs set `GO_STATE_TMP_WARN_FRACTION=2` in their env

## Leaves alone
- go-state.py; the knob comes from sk-xr6.113
- test_recheck (it uses a stub go-state)

## How to check
With `GO_STATE_TMP_WARN_FRACTION=0` exported in the shell, `python3 -m unittest test_closeout` still passes those two tests.

## Risk or cost
Tiny, tests only.

## Visual change
No
