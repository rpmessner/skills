---
id: sk-9nl
title: "Foreman disagreed on sk-xr6.88 stage change 10 (2026-12-23T22:27:56Z)"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-xr6.88
labels: []
created: 2026-12-23
closed: 2026-12-23
close_reason: "Same cause as sk-xki: sk-xr6.88's 16:55 hold and 17:13 recovery were logged with legacy --event rows, so the runner still reads the hold as recorded. Fixed under sk-xki."
---

## For you
Foreman predicted no next stage when sk-xr6.88 moved integrate → close-out.

## Why now
The stage change at 2026-12-23T22:27:56Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 9
- input merge_verified
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- merge verification logged

Foreman disagreement: sk-xr6.88, stage log index 9, 2026-12-23T22:27:56Z

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-xr6.88/loop.md` and match the `watch` line to stage log change 10. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `7aac0ec7dd2a1b1be98281604069136d027234c09259969e865b4d8159e3f1ff`.

## Visual change
No

## Notes
- 2026-12-23 docket: Backlog: Created without an approved epic
