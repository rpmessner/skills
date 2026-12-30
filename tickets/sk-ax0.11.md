---
id: sk-ax0.11
title: "Worker files run foreman's result check"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["fm-lvf.5"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Not needed: the owner accepted sk-q-c1de45b49169500b (instruction 347fb87c6806). The workflow scripts and old runner it changed are deleted (sk-biw, PR 429; sk-l7t, PR 430)."
---

## For you
Factory workers check their result with foreman's command where the runner is in use.

## Why now
fm-lvf.5 ships a foreman command for validate_result. A copy stays in skills while coordinator-run repos use the workers without foreman. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- factory/workers/{reviewer,recovery,answerer,coordinator}/worker.md

## Leaves alone
- validate_result.py itself (stays until every repo is on the runner)

## How to check
Each worker file names the foreman command, with the skills script as fallback for repos without the runner.

## Risk or cost
Small.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
