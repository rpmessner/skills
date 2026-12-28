---
id: sk-dok
title: "Foreman disagreed on sk-xr6.33 stage change 7 (2026-12-21T02:29:00Z)"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-xr6.33
labels: []
created: 2026-12-20
closed: 2026-12-20
close_reason: "Not a skills defect in dispatch's move: the merge was owner-approved at 99b7cd1 and checked by closeout.py approved before the pinned merge. Two causes: the watcher couldn't recover the approval head (foreman fm-0v5.16, P0), and the coordinator used 'approved --pull URL', which logs no merge-approval -> integrate row, so retire wrote a catch-up row without a head. That second cause is filed as sk-xr6.42."
---

## For you
Foreman predicted merge-approval when sk-xr6.33 moved merge-approval → integrate.

## Why now
The stage change at 2026-12-21T02:29:00Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 6
- input approved
- state awaiting_approve
- clear true
- visible false (current ticket; past labels not recoverable)
- approval head unrecoverable
- published head 99b7cd1100d8f9c3e2a0aa88828cdd4a6d4badba

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-xr6.33/loop.md` and match the `watch` line to stage log change 7. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `0b340d3d4ed3edcda2f8ea15ee25ff0330f745a4071f462c9e0d55d7bb4a624f`.

## Visual change
No

## Notes
- 2026-12-20 docket: Backlog: Created without an approved epic
