---
id: sk-04s.4
title: "Let the agent pick a design when settings allow it"
type: feature
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-n0r.3"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged in PR 396"
stage: "end"
---

## For you
A project can let the agent pick a design and show you afterwards, instead of waiting for you to choose.

## Why now
For small projects, waiting on every mockup slows work you don't mind changing later.

## Touches
- The design step of a build, and the record of who picked

## Leaves alone
- Projects set to "you always pick", which is every template
- Pictures, which are still made either way

## How to check
On a scratch project set to "agent picks", start a visual ticket: it goes on without you, and the picked design reaches you with the other pictures.

## Risk or cost
You may see a look you would not have picked. It can be changed per project or per ticket.

## Visual change
No

## Details
Decisions 6 (design pick), 7, 11.

- [ ] The record says the agent picked, never that the owner approved the design
- [ ] When docket can't tell whether the setting applies, the owner is asked

Spec: docket `docs/specs/project-settings.md`. Design pack: docket `docs/specs/project-settings.design.md`. Both approved in docket-q-b9f60f3566fe6a31; this breakdown in docket-q-8d5e012a7f6c8fcb.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
