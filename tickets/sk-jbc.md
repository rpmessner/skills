---
id: sk-jbc
title: "Foreman disagreed on sk-cez stage change 13 (2026-12-24T06:09:40Z)"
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
close_reason: "Same cause as sk-x1e: sk-cez's stage-log hold (loop.md rows 46-47) was never recovered, so Foreman still reads the build as held at publish -> merge-approval. Foreman is right. sk-cez's remaining stage changes (merge and close-out) will read the same way; the guard is sk-xr6.96 (building)."
---

## For you
Foreman predicted no next stage when sk-cez moved publish → merge-approval.

## Why now
The stage change at 2026-12-24T06:09:40Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 12
- input published
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- outcome recorded by coordinator

Foreman disagreement: sk-cez, stage log index 12, 2026-12-24T06:09:40Z

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-cez/loop.md` and match the `watch` line to stage log change 13. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `f409a4d522b73b5b6070636e87b62b3bc635e8133f1e15f7818f746030c17651`.

## Visual change
No

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
