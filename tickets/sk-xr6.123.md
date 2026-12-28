---
id: sk-xr6.123
title: "A prepared design round and a fresh step-up with a limited runner get the right slot grant"
type: bug
status: closed
priority: 3
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: sk-xr6.97
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch fix/sk-xr6.123-grant-jobs at 4ad047f3c54e and worktree ~/dev/utils/skills-worktrees/sk-xr6.123-grant-jobs kept."
stage: "review"
---

## For you
A prepared design round gets the grant job it needs, and a step-up round falls back correctly when its runner model is limited and a report already exists, so neither grant lapses.

## Why now
docket-nwi.66 (t805, 2026-12-27): a prepared design round received a 'new' grant, and the sk-xr6.97 fallback (a stale step_up grant doesn't block a fix round) needs checking for a fresh step-up with a limited runner and an existing report.

## Touches
- Reproduce both with fakes in `test_launch.py`.
- Fix the job `launch.py` asks for or redeems in each case.

## Leaves alone
- Ordinary build and fix-round grants.

## How to check
- A prepared design round asks for and redeems the design job, not 'new'.
- A fresh step-up with the step_to model limited and an existing report takes the documented fallback and redeems the grant it holds.

## Risk or cost
Small to medium: slot jobs. Run verify-factory-stage-log if stage events change.

## Visual change
No

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: fix/sk-xr6.123-grant-jobs 4ad047f3c54e, reviewed and passed, not published. Worktree and branch kept.
