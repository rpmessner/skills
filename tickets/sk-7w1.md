---
id: sk-7w1
title: "Foreman disagreed on sk-xr6.88 stage change 9 (2026-12-23T22:02:49Z)"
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
Foreman predicted merge-approval when sk-xr6.88 moved merge-approval → integrate.

## Why now
The stage change at 2026-12-23T22:02:49Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 8
- input approved
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- approval head 44d308415b52a6cc0eb2985b3b9cf7d38c2aebc0
- published head 44d308415b52a6cc0eb2985b3b9cf7d38c2aebc0

Foreman disagreement: sk-xr6.88, stage log index 8, 2026-12-23T22:02:49Z

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-xr6.88/loop.md` and match the `watch` line to stage log change 9. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `7aac0ec7dd2a1b1be98281604069136d027234c09259969e865b4d8159e3f1ff`.

## Visual change
No

## Notes
- 2026-12-23 docket: Backlog: Created without an approved epic
