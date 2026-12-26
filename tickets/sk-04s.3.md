---
id: sk-04s.3
title: "Builds follow the stage settings"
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
close_reason: "Merged in PR 394 (06ffe736): publish skips review by settings; skipped event in factory.yaml"
stage: "end"
---

## For you
Design, review and trying a change out can each run always, only for risky changes, or never. The ticket's history says which were skipped and why.

## Why now
Projects you are only playing with don't need every stage, and today none can be skipped by choice.

## Touches
- The shared stage table, with the few new paths that skipping needs
- The stage log, which records skipped stages differently from finished ones
- A recording for each visual change you can try

## Leaves alone
- Stages that always run: prepare, build, publish, merge and close-out
- Projects that have not moved over

## How to check
Turn review off for non-visual changes on a scratch project and start a ticket. History says "skipped by settings", and no passed review is recorded.

## Risk or cost
Visual changes in moved projects need a recording before their pull request can open, which is new.

## Visual change
No

## Details
Decisions 6, 7, 8, 12, 15, 16.

Consumes: docket's answer on which stages apply.

- [ ] Spec acceptance check 4
- [ ] Review for visual changes stays on unless "visual changes can skip review" is also on
- [ ] If a pull request turns out risky after a stage was skipped for not being risky, the build goes back to that stage before it can merge
- [ ] A trial record stays good after change documents are added or a clean base merge that leaves the tried files alone
- [ ] Changing the stage table rebuilds the runner in the same change

Spec: docket `docs/specs/project-settings.md`. Design pack: docket `docs/specs/project-settings.design.md`. Both approved in docket-q-b9f60f3566fe6a31; this breakdown in docket-q-8d5e012a7f6c8fcb.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
