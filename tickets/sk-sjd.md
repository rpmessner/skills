---
id: sk-sjd
title: "Foreman disagreed on sk-xr6.78 stage change 11 (2026-12-23T19:04:27Z)"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-xr6.78
labels: []
created: 2026-12-23
closed: 2026-12-23
close_reason: "Same cause as sk-xki: the coordinator logged sk-xr6.78's owner-instructed hold with the legacy --event form, so no typed recovery followed. Fixed under sk-xki."
---

## For you
Foreman predicted no next stage when sk-xr6.78 moved integrate → close-out.

## Why now
The stage change at 2026-12-23T19:04:27Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 10
- input merge_verified
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- merge verification logged

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-xr6.78/loop.md` and match the `watch` line to stage log change 11. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `7aac0ec7dd2a1b1be98281604069136d027234c09259969e865b4d8159e3f1ff`.

## Visual change
No

## Notes
- 2026-12-23 docket: Backlog: Created without an approved epic
