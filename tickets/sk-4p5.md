---
id: sk-4p5
title: "Foreman disagreed on sk-78y stage change 11 (2026-12-25T05:28:56Z)"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-78y
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Coordinator error, not a runner bug: for the sent-back PR 371 takeover I logged sk-78y merge-approval -> correct (off-graph). The factory row for sent_back from awaiting_approve goes to reviewing, so the stage should have been logged --to review. Lesson filed separately."
---

## For you
Foreman predicted merge-approval when sk-78y moved merge-approval → correct.

## Why now
The stage change at 2026-12-25T05:28:56Z disagreed with the runner in Phase W. It breaks the agreement streak.

## Touches
Replay this change using the pinned table and these recorded inputs:

- stage log index 10
- input approved
- state awaiting_approve
- clear true
- visible false (current ticket; past labels not recoverable)
- approval head unrecoverable
- published head b42688076796c188fe2fef968e3c369b748080be

Foreman disagreement: sk-78y, stage log index 10, 2026-12-25T05:28:56Z

## Leaves alone
The coordinator's build, its stage and its approvals. This was observation only.

## How to check
Open `builds/sk-78y/loop.md` and match the `watch` line to stage log change 11. Replay its inputs and compare the destination.

## Risk or cost
A missing fact or a missing rule can prevent the runner from taking over safely. The record is from Foreman 0.1.0 with factory digest `f409a4d522b73b5b6070636e87b62b3bc635e8133f1e15f7818f746030c17651`.

## Visual change
No

## Notes
- 2026-12-25 docket: Backlog: Created without an approved epic
