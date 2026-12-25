---
id: sk-xr6.105
title: "closeout.md names the stage to log when the coordinator fixes a sent-back PR"
type: chore
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: sk-4p5
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 374: closeout.md Takeover names --to review for a sent-back fix."
stage: "end"
---

## For you
When the coordinator fixes a sent-back PR itself, closeout.md names the stage to log, so its record stays on the factory graph and foreman doesn't report a disagreement.

## Why now
On 2026-12-25 the coordinator took over sk-78y's sent-back PR 371 (a merge conflict) and logged `loop_record.py stage sk-78y --to correct`. The factory row for `sent_back` from `awaiting_approve` goes to `reviewing`, so that step was off-graph. Foreman filed sk-4p5 for the disagreement, breaking its agreement streak. `closeout.md` → Takeover says to run `docket doc takeover` but doesn't say which stage to log for a sent-back fix. After a fix commit, the habit from other cases is `--to correct`.

## Touches
- `skills/dispatch/closeout.md` → Sent back / Takeover: for a coordinator fix of a sent-back PR, log `--to review` (the factory's `sent_back` row), commit the fix, then `launch.py review-start`. Keep `--to correct` for a fix during review.

## Leaves alone
`factory.yaml`, scripts.

## How to check
- `closeout.md` names the stage for a sent-back takeover, matching the `awaiting_approve` rows in `factory/factory.yaml`.
- `python3 scripts/check.py` passes.

## Risk or cost
Docs only.

## Visual change
No
