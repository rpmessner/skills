---
id: sk-4v2.1
title: "Build records use ~ from the start, so local and committed copies match"
type: bug
status: closed
priority: 2
parent: sk-4v2
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 383: docket records under ~ are rewritten by tilde_records.py; recovery.md documents running it per checkout."
stage: "end"
---

## For you
Build records you have not touched stop showing up as changed.

## Why now
Publishing shortens the home folder to ~ in the committed copy but leaves the full path in the local one. That explains nearly all of the 727 modified build files in the docket checkout.

## Touches
- The scripts that write briefs, stage logs and check results
- A one-time cleanup of local copies that differ only by the home folder

## Leaves alone
- Records with any other difference
- Commands and settings that need a full path to run

## How to check
Start and finish a build, publish its records, and run git status: they do not show as modified.

## Risk or cost
Some scripts compare these paths with real folders, so they must read both forms.

## Visual change
No

## Details
- [ ] Every reader of a recorded path accepts ~ and the full path, including records already on disk
- [ ] The cleanup changes a file only when the home folder is its sole difference from the committed copy, and lists the rest
- [ ] A test fails if a writer records the full home folder again

Agreed in docket-q-491c792d846b3215. Measured in the docket checkout on 2026-12-25.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
