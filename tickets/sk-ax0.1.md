---
id: sk-ax0.1
title: "Owner asks go through docket question new and step create"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["docket-q9m.1","dot-uef.1","fm-0v5.11"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Done by skills PR 435: ask.py and its tests are deleted, and every skills caller uses docket question new / step create --one-ask. No caller remains in foreman or docket (docket has comments only). The dotfiles guard's dead ask.py branch is dot-uef.6. Owner answer in sk-q-76dec5863e1e21ee: finish removing the py scripts if they're done."
---

## For you
Coordinators and owner chat file questions and steps with docket commands; docket itself refuses or reuses a duplicate ask.

## Why now
docket-q9m.1 moves ask.py's reuse rule and checkout lock into docket; dotfiles dot-uef.1 makes the guards accept the docket form first. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- Callers of `ask.py` in skills docs and scripts switch to the docket verbs
- `ask.py` becomes a forwarder. The old script stays as a forwarder with the same stdout JSON, exit codes and stderr text, so foreman, docket and the dotfiles hooks keep working by path.

## Leaves alone
- How asks are worded (dispatch → Owner asks)

## How to check
With a fake docket, filing the same ask twice reuses the first; `ask.py` still works by path and prints the same output.

## Risk or cost
Small. Foreman doesn't call ask.py.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
- 2026-12-26 user: docket-q9m.1 merged (docket #623): question new and step create reuse an open matching ask; --one-ask applies ask.py's one-ask rule and treats an open PR as the ask. Not installed yet; build against docket main. Still paused per owner plan b93cab516d7c, blocked by dot-uef.1 and fm-0v5.11.
- 2026-12-29 user: Reopened: the owner reopened sk-q-76dec5863e1e21ee 25 seconds after accepting it, so I undid my close. It waits for their new answer.
