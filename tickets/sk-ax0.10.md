---
id: sk-ax0.10
title: "Remove loop_record.py's tally subcommand"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["fm-lvf.4"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Not needed: the owner accepted sk-q-c1de45b49169500b (instruction 347fb87c6806). The workflow scripts and old runner it changed are deleted (sk-biw, PR 429; sk-l7t, PR 430)."
---

## For you
The phase-1 progress count lives in foreman.

## Why now
fm-lvf.4 moves the tally reader into foreman after fm-0v5.11 (the count it closes on). Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- `loop_record.py` tally (~1100-1255) and its tests; dispatch SKILL.md's tally line

## Leaves alone
- The stage log writer (verify-factory-stage-log runs on this change)

## How to check
foreman's tally matches the last skills tally; `loop_record.py tally` is gone and gates pass.

## Risk or cost
Small. loop_record.py is a foreman protected path.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
