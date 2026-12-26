---
id: sk-s68
title: "Foreman disagreed on sk-q7r stage change 2 (2026-12-23T15:07:27Z)"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-q7r
labels: []
created: 2026-12-23
closed: 2026-12-23
close_reason: "Not a defect: Foreman watcher's pinned factory table (1c66e6f, digest 4abb15f3) predated sk-xr6.26's table change, so its go guard was false on every select. Foreman's coordinator confirmed, stopped the watcher and is bumping the pin in foreman."
---

## For you
Foreman predicted no next stage when sk-q7r moved select → prepare.

## Why now
The stage change at 2026-12-23T15:07:27Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 1
- input go_ready
- state waiting
- clear true
- visible false (current ticket; past labels not recoverable)
- selection launch recorded true
- historical Go, claim and capacity not independently recoverable
- compiled digest currently matches false

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-q7r/loop.md` and match the `watch` line to stage log change 2. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `4abb15f3eae2e2ee51a5d9b56304bf753a11a5d39f1881dfed3f7ec9a9578b69`.

## Visual change
No

## Notes
- 2026-12-23 docket: Backlog: Created without an approved epic
