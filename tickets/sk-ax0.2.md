---
id: sk-ax0.2
title: "Owner instructions go through docket's instruction commands"
type: task
status: closed
priority: 2
parent: sk-ax0
blocked_by: ["docket-q9m.2","dot-uef.2","fm-0v5.11"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Not needed: the owner accepted sk-q-c1de45b49169500b (instruction 347fb87c6806). The workflow scripts and old runner it changed are deleted (sk-biw, PR 429; sk-l7t, PR 430)."
---

## For you
Instruction outcomes, stops and resumes are docket records written by docket commands; the Herdr terminal lookup stays in skills.

## Why now
docket-q9m.2 adds the ordinary instruction kind; dotfiles dot-uef.2 makes the guards accept it first. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- `instruct.py` callers in skills switch; `instruct.py` keeps only the Herdr lookup (`terminal()`) and forwards the rest. The old script stays as a forwarder with the same stdout JSON, exit codes and stderr text, so foreman, docket and the dotfiles hooks keep working by path.

## Leaves alone
- The instruction note format foreman parses (repo_facts.ex:12) until fm-lvf.1 switches

## How to check
With a fake docket, acting/seen/done/paused outcomes and stop/resume round-trip; `instruct.py` still works by path.

## Risk or cost
Small to medium: the owner-record guards protect this path.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): back to its current approval when fm-0v5.13 closes; the foreman coordinator will say so.
- 2026-12-27 user: docket-q9m.2 merged (docket #626): ordinary instructions are docket records with outcome, stop and resume; contract v1 adds the commands map. Not installed yet. Still paused per owner plan, blocked by dot-uef.2 and fm-0v5.11.
