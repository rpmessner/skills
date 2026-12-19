---
id: sk-cez
title: "launch.py and loop_record write ~ paths in build records, so the home-path check passes in the main checkout"
type: bug
status: open
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-3du
labels: []
created: 2026-12-19
closed: null
close_reason: null
stage: "build"
---

## For you
The skills check passes in the main checkout without hand edits, and build records never hold the home path, committed or not.

## Why now
After sk-3du merged, python3 scripts/check.py in the main checkout reported 2 errors. builds/sk-4wr.3/loop.md and builds/sk-73e/loop.md are tracked records that dispatch had updated locally with absolute worktree and checkout paths. The coordinator rewrote them by hand. Untracked loop.md and brief.md files (sk-2vn, sk-a8h and others) hold the path too. publish and records scrub on commit, but every local update to a tracked record trips the check until then. Dotfiles raised the same thing for briefs and reports.

## Touches
- launch.py brief fills and loop_record.py: write paths under the home folder as ~/… (expand where a path is used).
- The report template's paths, the same way.
- Tests with a fake HOME.

## Leaves alone
The check itself and the publish/records scrub (keep both as backstops).

## How to check
A new launch's brief.md and loop.md, and a loop_record update, contain no home prefix. check.py passes in the main checkout after a launch. The dispatch suites pass on both Pythons.

## Risk or cost
Low to medium: every place that reads a path back from loop.md must expand ~. Grep for readers.

## Visual change
No

## Notes
- 2026-12-19 docket: Backlog: Created without an approved epic
