---
id: sk-rwl
title: "Launch builds in a linked code repo (docket code_repo)"
type: task
status: in_progress
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-17
closed: null
close_reason: null
---

## For you
Projects whose tickets live in a separate folder can still be built: dispatch puts the build worktree and branch in the linked code repo, while tickets, briefs, loop and reports stay with the tickets.

## Why now
docket-uh3 (in progress, docket) adds docket.toml keys code_repo and work_branch, and an optional absolute 'code_repo' (verified checkout) in 'docket branch --json' for linked projects. Unlinked output is unchanged. Requested by the docket coordinator (t1fx). Merge only after docket-uh3 merges.

## Touches
skills/dispatch/scripts/launch.py (worktree target, 'git worktree add', base SHA, worktree checks in prepare/start/restart), closeout.py publish/retire where they read the worktree's repo, their tests, dispatch SKILL.md if the brief or loop record names the code repo.

## Leaves alone
Ticket, brief, loop and report paths (still from the ticket checkout). Unlinked projects: identical behaviour and output.

## How to check
Tests: with a fake 'docket branch --json' carrying code_repo, launch creates the worktree with 'git -C <code_repo> worktree add' and the branch in code_repo; brief and loop land in the ticket checkout. Without code_repo, existing tests pass unchanged. Scratch run against docket-uh3's real output once it merges.

## Risk or cost
Publish and retire must act on the code repo's remote and branch, not the ticket repo's. A wrong guess pushes or removes in the wrong repo, so close-out paths need tests too.

## Visual change
No

## Notes
Depends on docket-uh3 (docket repo; not a local dep).
- 2026-12-17 docket: Backlog: Created without an approved epic
