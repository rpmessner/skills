---
id: sk-4ue
title: "sync-main: keep the main checkout on the work branch when it differs from the default"
type: bug
status: in_progress
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-19
closed: null
close_reason: null
stage: "build"
---

## For you
Projects whose work branch isn't GitHub's default branch (for example staging, with production as the default) keep working tickets in their main checkout after sync-main.

## Why now
Raised by docket's coordinator, from docket-a03 and again docket-40o. skills/dispatch/scripts/sync-main.py checkout_base already resolves a separate work branch (docket's work_branch), but it refuses unless the main checkout is on origin's default branch ('expected default branch'). For a production/staging project, that puts the main checkout on production, which has no docket.toml or tickets/ until tickets reach production. Ticket commands there fail, and docket's build-branch recognition (it needs tickets/ on disk in the main checkout) can't match builds. 'docket branch' still works.

## Touches
- sync-main.py checkout_base: require the main checkout to be on the work branch when work != default, and fast-forward that branch. Keep today's behaviour when they're equal.
- Check closeout.py (publish base, integrate, retire) and launch.py prepare (worktree base) for the same default-branch assumption, and make them agree.
- Tests for both cases.
- The dispatch and onboarding docs line on where the main checkout sits.

## Leaves alone
docket itself, and repos whose work branch is the default.

## How to check
A test project whose work branch is staging and default is production: sync-main leaves the main checkout on staging, fast-forwarded, and docket ready runs there. The suites pass on both Pythons.

## Risk or cost
Medium. sync-main runs after every merge in every repo; the equal-branch path must not change.

## Visual change
No

## Notes
- 2026-12-19 docket: Backlog: Created without an approved epic
