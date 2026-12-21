---
id: sk-xr6.43
title: "Main's closeout tests fail after PRs 285 and 286 merged together"
type: bug
status: open
priority: 1
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-20
closed: null
close_reason: null
stage: "build"
---

## For you
Main's dispatch suite passes again, so every publish stops failing its gates on two tests no build touched.

## Why now
2026-12-21. sk-xr6.33 (PR 285) added two closeout tests using the build name 'build'. sk-dlo (PR 286) then made launch.py require <ticket id>-<slug> names, and its fake hc names the launched terminal after --name. Each PR passed its own gates; merged together, test_go_after_pick_names_the_retire_command_then_launches and test_retire_keeps_a_live_answered_design_round fail on main. The publishes of sk-xr6.38 and sk-xr6.27 failed their gates on them.

## Touches
skills/dispatch/scripts/test_closeout.py only: those two tests use the name x-1-build and the terminal the fixture launched.

## Leaves alone
launch.py and closeout.py.

## How to check
Both tests pass; the dispatch suite passes on both Pythons.

## Risk or cost
Small: test fixtures only.

## Visual change
No

## Notes
- 2026-12-20 user: 2026-12-21 coordinator: fix committed at 8e4db31 on fix/sk-xr6.43-main-test-names (worktree ~/dev/utils/xr6-43-main-test-names), based on main feb7eff. Dispatch suite there: Ran 943 tests, OK; scripts/check.py ok. Not pushed: skills is parked. When it returns, push, open the PR with the pr skill, then regate sk-xr6.38 and sk-xr6.27.
