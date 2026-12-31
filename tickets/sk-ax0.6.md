---
id: sk-ax0.6
title: "Delete the ask.py forwarder"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["dot-uef.6","sk-ax0.1"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Done by skills PR 435: ask.py and its tests are deleted, and every skills caller uses docket question new / step create --one-ask. No caller remains in foreman or docket (docket has comments only). The dotfiles guard's dead ask.py branch is dot-uef.6. Owner answer in sk-q-76dec5863e1e21ee: finish removing the py scripts if they're done."
---

## For you
Nothing calls the old path any more, so the forwarding code goes.

## Why now
The last step of its move: every caller (skills, foreman, dotfiles) has switched. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- The forwarding code and its tests; docs that still name the old path

## Leaves alone
- Anything a remaining caller still uses

## How to check
`rg` over skills, foreman, docket and dotfiles finds no caller of the removed path; all gates pass.

## Risk or cost
Small, once every caller has switched. Dotfiles' drop-old-name ticket is added as a blocker when filed.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
