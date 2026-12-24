---
id: sk-xr6.95
title: "Regate the next pull request in line when main moves, before the owner approves it"
type: task
status: in_progress
priority: 2
parent: sk-xr6
blocked_by: []
related: ["sk-xr6.92"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-23
closed: null
close_reason: null
stage: "review"
---

## For you
When you approve the next pull request in line, its gates have usually already passed against current main, so it can go in right away.

## Why now
On 2026-12-23 skills pull request 350 opened at 5:27 PM EST and 348 went into main seconds later. The gates on 350 were rerun only after the approval at 8:20 PM, a run of about 26 minutes while 9 of 10 build slots sat empty. The owner answered sk-q-a6bb07b22daf3c17: "File it, next in line only".

## Touches
- `skills/dispatch/closeout.md`: when main moves, run `closeout.py regate` on the next pull request in line while it waits for the owner. The coordinator decides which one is next, by its merge order.
- `closeout.py`, only if regate can't run before approval or its receipt can't be reused after it. Check that first.

## Leaves alone
The approval rules, the check at merge time that the base still matches, and pull requests further back in line.

## How to check
- Main moves while two pull requests wait: only the next in line is regated, and only once for that base.
- The owner then approves with main unchanged: it goes in without another gate run.
- Main moves again, or during the run: the old receipt is not accepted.
- The regate fails: the coordinator is told before the owner approves.

## Risk or cost
More machine time: up to one full gate run each time main moves, one at a time. Some runs are wasted if main moves again.

## Visual change
No
