---
id: sk-ji4
title: "Foreman disagreed on sk-gmv.4 stage change 9 (2026-12-25T18:25:53Z)"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-gmv.4
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Coordinator error: on taking back from the runner, t82n released sk-gmv.4's docket hold but logged no recovery event, so the record still showed the runner's hold. Recovery events now logged for sk-gmv.4, sk-cmw and sk-gmv.5; lesson filed."
---

## For you
Foreman predicted build when sk-gmv.4 moved build → review.

## Why now
The stage change at 2026-12-25T18:25:53Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 8
- input reported
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- input inferred from coordinator destination
- reported input implied by review entry; historical report not linked

Foreman disagreement: sk-gmv.4, stage log index 8, 2026-12-25T18:25:53Z

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-gmv.4/loop.md` and match the `watch` line to stage log change 9. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `f409a4d522b73b5b6070636e87b62b3bc635e8133f1e15f7818f746030c17651`.

## Visual change
No

## Notes
- 2026-12-25 docket: Backlog: Created without an approved epic
