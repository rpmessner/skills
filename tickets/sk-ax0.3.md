---
id: sk-ax0.3
title: "Go queue reads come from docket ready --go and docket stalled"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["docket-q9m.3","docket-q9m.4","dot-uef.3","fm-0v5.11"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Not needed: the owner accepted sk-q-c1de45b49169500b (instruction 347fb87c6806). The workflow scripts and old runner it changed are deleted (sk-biw, PR 429; sk-l7t, PR 430)."
---

## For you
Each wake reads the Go queue from docket; go-state.py keeps only machine health (/tmp pressure) and forwards the rest.

## Why now
docket-q9m.3 and docket-q9m.4 move go-state's record reads into docket after docket-n0r.10; dotfiles dot-uef.3 switches the stalled-Go hook. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- `go-state.py` switches to the docket reads; the dispatch docs that read it. The old script stays as a forwarder with the same stdout JSON, exit codes and stderr text, so foreman, docket and the dotfiles hooks keep working by path. recheck.py finds it beside itself.

## Leaves alone
- /tmp pressure (stays here)

## How to check
With fake docket output, every go-state field and exit code (0, 3, 4, 1) matches today's for the same records.

## Risk or cost
Medium: every coordinator wake and the stalled-Go hook read it.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
