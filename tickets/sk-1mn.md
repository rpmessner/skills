---
id: sk-1mn
title: "Foreman disagreed on sk-xr6.88 stage change 7 (2026-12-23T18:43:00Z)"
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
close_reason: "Duplicate of sk-xki: the same sk-xr6.88 stage change 7, refiled by Foreman's watcher after sk-xki was retitled. Cause: untyped legacy hold and recovery rows, being fixed under sk-xki."
---

## For you
Foreman predicted review when sk-xr6.88 moved review → publish.

## Why now
The stage change at 2026-12-23T18:43:00Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 6
- input verdict_pass
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- verdict pass (stage check)

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-xr6.88/loop.md` and match the `watch` line to stage log change 7. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `7aac0ec7dd2a1b1be98281604069136d027234c09259969e865b4d8159e3f1ff`.

## Visual change
No

## Notes
- 2026-12-23 docket: Backlog: Created without an approved epic
