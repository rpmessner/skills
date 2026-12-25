---
id: sk-gmv.6
title: "Decide whether the runner spec still keeps every dispatch script in skills (Q4)"
type: task
status: closed
priority: 2
parent: sk-gmv
blocked_by: []
related: []
supersedes: []
discovered_from: sk-gmv.2
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "Merged PR 373: runner spec Q4 lets tally, validate_result and repo_factory move into foreman (sk-q-a64a6cf1c1e68bb4)."
stage: "end"
---

## For you
You decide whether the foreman runner spec's rule still stands, that every dispatch script stays in the skills repo (its Q4), before any dispatch code moves into foreman.

## Why now
The accepted dispatch audit (`builds/sk-gmv.2/report.md#effect-on-the-foreman-runner`) recommends moving `tally`, `validate_result.py` and `repo_factory.py` into foreman. `docs/specs/factory-runner.md:72` says "The scripts stay the one implementation of each step (Q4)". You chose this decision as a first step on 2026-12-24 (sk-q-e282f24dcfeade86).

## Touches
A docket question to you, with the spec line and the audit section as evidence. Then record the answer in `docs/specs/factory-runner.md` (Q4) and tell foreman's coordinator.

## Leaves alone
All code. The moves themselves are later tickets.

## How to check
- The question is answered and the spec's Q4 line matches the answer.

## Risk or cost
One question; it blocks only the moves into foreman.

## Visual change
No

## Notes
- 2026-12-25 user: Owner answered sk-q-a64a6cf1c1e68bb4 (2026-12-25): relax Q4 for read-only pieces; tally, validate_result and repo_factory may move into foreman. Next: record it at docs/specs/factory-runner.md line 72 (Non-goals, Q4) and tell foreman's coordinator (t807).
