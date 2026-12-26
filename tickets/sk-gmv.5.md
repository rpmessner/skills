---
id: sk-gmv.5
title: "Delete closeout capture validation"
type: chore
status: closed
priority: 2
parent: sk-gmv
blocked_by: []
related: []
supersedes: []
discovered_from: sk-gmv.2
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "Merged PR 377: closeout capture validation deleted (check_captures and its ancestry, path and base-move refusals)."
stage: "end"
---

## For you
Publish stops checking screenshot captures in `closeout.py`, about 190 lines plus tests. The reviewer and you still see every picture in the PR.

## Why now
The accepted dispatch audit (`builds/sk-gmv.2/report.md#first-three-deletions-each-one-pr`, item 3) found that the capture checks needed their own fixes (sk-xr6.69, sk-xr6.81 twice, sk-pif). You chose to delete them on 2026-12-24 (sk-q-e282f24dcfeade86).

## Touches
- `skills/dispatch/scripts/closeout.py`: `check_captures`, `capture_sections`, `capture_file_lines`, `check_owner_names`, `added_capture_lines`, `capture_source_lines`, `recapture_message`, `require_capture_ancestor`, `capture_neutral`, `check_capture_head`, `publication_design` and `template_lines`, their call sites and tests.
- Any `closeout.md` lines that describe those refusals.

## Leaves alone
Merge approval, gates, review evidence and design-round image publishing (`design-images`).

## How to check
- Publish tests pass without the capture refusals. `verify-merge-approval` and the dispatch suite pass on both Pythons.
- `rg` finds no caller left.

## Risk or cost
A stale picture could reach a PR; the reviewer and you would see it there. One PR.

## Visual change
No
