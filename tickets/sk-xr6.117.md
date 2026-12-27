---
id: sk-xr6.117
title: "Dispatch records when a test pass starts"
type: feature
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 418: dispatch records when a test pass starts"
stage: "end"
---

## For you
Docket will be able to say "Tests running" and since when, instead of leaving you to guess.

## Why now
Slow test passes held up merges on 25 and 26 December, and nothing on screen showed it. Docket's new Home page needs this fact.

## Touches
- The build record: one new line when a test pass starts

## Leaves alone
- Which tests run, and when
- The result line, which stays as it is

## How to check
Start a test pass and look at the ticket's build record: a start line appears at once, and the result line when it ends.

## Risk or cost
Small. Everything that reads build records must ignore a line it does not know.

## Visual change
No

## Details
Docket spec decision 35.

**Produces:** a start line with the ticket, the check, the commit and the time, matched to its result line.

- [ ] Written before the tests start, for builds and for the coordinator's own passes
- [ ] A pass that is killed leaves a start with no result, and the next pass still works
- [ ] Installed docket, foreman and skills readers accept a record that has the line

Spec: docket `docs/specs/home.md`. Design pack: docket `docs/specs/home.design.md`. Both approved in docket-q-db6e47c0565b684f; this breakdown in docket-q-0ef0f70a6ef8a409. Mockup: layout B, picked in docket-q-60d972c9905a2085.

## Notes
- 2026-12-26 docket: Backlog: Deferred by request
