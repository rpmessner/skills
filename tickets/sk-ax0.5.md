---
id: sk-ax0.5
title: "Close-out publishes records from docket's records plan"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["docket-q9m.6","dot-uef.4","fm-0v5.11"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Not needed: the owner accepted sk-q-c1de45b49169500b (instruction 347fb87c6806). The workflow scripts and old runner it changed are deleted (sk-biw, PR 429; sk-l7t, PR 430)."
---

## For you
Which files are records, and what a records tree holds, come from docket; close-out keeps the branch, push and pull request.

## Why now
docket-q9m.6 adds `docket records plan` after docket-p9m.12 and docket-ivk; dotfiles dot-uef.4 updates the owner-chat refusal. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- `closeout.py` build_records, write_documents and the records tree read the docket plan

## Leaves alone
- The push and PR (stay here)
- approved, require_approval, gate_record, require_gates, passing, build_pull (verify-merge-approval)

## How to check
With a fake docket plan, `records --list` and a records PR carry exactly the planned files.

## Risk or cost
Medium. closeout.py is a foreman protected path: batch with fm-lvf.3's pin bump.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
