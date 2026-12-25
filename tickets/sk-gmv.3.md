---
id: sk-gmv.3
title: "Delete dispatch build scores"
type: chore
status: closed
priority: 2
parent: sk-gmv
blocked_by: []
related: []
supersedes: []
discovered_from: sk-gmv.2
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "Merged PR 372 (4c01736): scores.py and the loop_record scores functions are deleted."
stage: "end"
---

## For you
Dispatch drops the unused build scores feature, about 160 lines of code plus its tests.

## Why now
The accepted dispatch audit (`builds/sk-gmv.2/report.md#first-three-deletions-each-one-pr`, item 1) found one commit (sk-rjs), no fixes, and no procedure that reads the scores. You chose these first steps on 2026-12-24 (sk-q-e282f24dcfeade86).

## Touches
- Deletes `skills/dispatch/scripts/scores.py`, `test_scores.py`, and `measure_scores`, `append_scores`, `build_stages`, `score_config` and `_publish_minutes` with their callers, including the `append_scores` call in `closeout.py` retire.
- Removes the sentence about scores in `closeout.md`.

## Leaves alone
Old `- Scores:` lines in existing `loop.md` files, and everything else in retire.

## How to check
- Before deleting, `rg` shows nothing reads `- Scores:` (foreman's `tally.ex` is the place to check).
- The dispatch suite passes on both Pythons, and retire still works in its tests.

## Risk or cost
Small; one PR.

## Visual change
No
