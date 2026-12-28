---
id: sk-pxg
title: "Foreman disagreed on sk-cez stage change 14 (2026-12-24T15:06:41Z)"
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
close_reason: "Same cause as sk-x1e and sk-jbc: sk-cez's stage-log hold (loop.md rows 46-47) was never recovered, so Foreman read every later change as held. Foreman is right. sk-cez is now retired, so no more of these; the guard is sk-xr6.96 (PR 357, approved, merging)."
---

## For you
Foreman predicted merge-approval when sk-cez moved merge-approval → integrate.

## Why now
The stage change at 2026-12-24T15:06:41Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 13
- input approved
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- approval head e1a0c027b8befc03bfb2b5bf1294645e1d836aef
- published head e1a0c027b8befc03bfb2b5bf1294645e1d836aef

Foreman disagreement: sk-cez, stage log index 13, 2026-12-24T15:06:41Z

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-cez/loop.md` and match the `watch` line to stage log change 14. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `f409a4d522b73b5b6070636e87b62b3bc635e8133f1e15f7818f746030c17651`.

## Visual change
No

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
