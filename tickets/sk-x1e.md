---
id: sk-x1e
title: "Foreman disagreed on sk-cez stage change 12 (2026-12-24T05:41:46Z)"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-cez
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "Coordinator slip, not a runner gap: sk-cez's holds (loop.md rows 46-47) were cleared in docket without a recovery event before the merge round, so the publish moved review -> publish while the log still showed held. Foreman's prediction was right. Guard filed as a lesson ticket under sk-xr6."
---

## For you
Foreman predicted review when sk-cez moved review → publish.

## Why now
The stage change at 2026-12-24T05:41:46Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 11
- input verdict_pass
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- verdict pass (stage check)

Foreman disagreement: sk-cez, stage log index 11, 2026-12-24T05:41:46Z

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-cez/loop.md` and match the `watch` line to stage log change 12. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `f409a4d522b73b5b6070636e87b62b3bc635e8133f1e15f7818f746030c17651`.

## Visual change
No

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
