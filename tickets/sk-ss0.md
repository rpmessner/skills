---
id: sk-ss0
title: "Foreman disagreed on sk-xr6.88 stage change 8 (2026-12-23T18:43:07Z)"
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
close_reason: "Duplicate of sk-xki: same cause (sk-xr6.88's untyped hold and recovery rows written with the legacy --event syntax), next stage move."
---

## For you
Foreman predicted no next stage when sk-xr6.88 moved publish → merge-approval.

## Why now
The stage change at 2026-12-23T18:43:07Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 7
- input published
- state held
- clear false
- visible false (current ticket; past labels not recoverable)
- hold still recorded
- outcome recorded by coordinator

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-xr6.88/loop.md` and match the `watch` line to stage log change 8. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `7aac0ec7dd2a1b1be98281604069136d027234c09259969e865b4d8159e3f1ff`.

## Visual change
No

## Notes
- 2026-12-23 docket: Backlog: Created without an approved epic
