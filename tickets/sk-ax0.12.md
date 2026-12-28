---
id: sk-ax0.12
title: "Move harness code into its own package"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["dot-uef.5","sk-0kq.12"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch refactor/sk-ax0.12-harness-package at 64eb5248a54e and worktree ~/dev/utils/skills-worktrees/sk-ax0.12-harness-package kept."
stage: "review"
---

## For you
Pi, agy, Claude and Codex code and model fallback live in one package inside skills, out of launch.py.

## Why now
Audit row 6 (about 1,317 lines). Waits for sk-0kq.12 (PR 385, which rewrites worker harness choice) and dotfiles dot-uef.5 (the recheck service imports model_fallback). Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- Harness code and `model_fallback.py` into a package; launch.py imports it; harness tests move with it

## Leaves alone
- launch.py's command line (foreman calls it)

## How to check
Every launch, fallback and harness test passes; recheck.py (or its replacement) still imports model fallback or is gone.

## Risk or cost
Medium: the code that failed in the first runner drive.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: refactor/sk-ax0.12-harness-package 64eb5248a54e, not published. Worktree and branch kept.
