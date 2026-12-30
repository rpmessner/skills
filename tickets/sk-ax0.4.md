---
id: sk-ax0.4
title: "Launch takes its slot through docket slot check"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["docket-q9m.5","dot-uef.4","fm-0v5.11"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Not needed: the owner accepted sk-q-c1de45b49169500b (instruction 347fb87c6806). The workflow scripts and old runner it changed are deleted (sk-biw, PR 429; sk-l7t, PR 430)."
---

## For you
Starting a build asks docket once for its grant; launch.py no longer carries the grant rules.

## Why now
docket-q9m.5 adds `docket slot check` after the slot and collision weeks (docket-nwi.22, docket-p9m.19.5); dotfiles dot-uef.4 updates the owner-chat refusals. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- `launch.py` slot code (grant_for, require_grant, inherited_finishing_grant, redeem_slot, check_launching) calls the docket command

## Leaves alone
- `launch.py`'s refusal of a start without a grant: same exit and text (foreman matches it)
- `factory_step` calls in prepare/start (verify-factory-stage-log)

## How to check
With a fake docket, a granted start redeems once; no grant refuses with today's text; a finishing grant carries over.

## Risk or cost
Medium: every launch. No foreman change.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
