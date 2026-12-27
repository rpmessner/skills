---
id: sk-04s.11
title: "A trial record stays good across change documents and clean base merges"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.3"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 409: a trial record stays good across change documents and clean base merges"
stage: "end"
---

## For you
A change you've tried doesn't need trying again just because change documents were added, or main was merged in without touching the tried files.

## Why now
Split from sk-04s.3 on 2026-12-26 (its checklist item 4).

## Touches
- `closeout.py`: the trial record check, following `review_covers_start`'s pattern for reviews.

## Leaves alone
- Projects that haven't moved to settings.
- Stages that always run.

## How to check
A trial at head A; then a documents commit, or a clean base merge that leaves the tried files alone → the trial still counts. A merge that changes a tried file → it doesn't.

## Risk or cost
Small to medium.

## Visual change
No
