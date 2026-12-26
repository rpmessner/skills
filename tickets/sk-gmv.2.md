---
id: sk-gmv.2
title: "Audit dispatch scripts: delete, keep or move"
type: task
status: closed
priority: 2
parent: sk-gmv
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: ["wayfinder:research"]
created: 2026-12-24
closed: 2026-12-24
close_reason: "Results accepted"
stage: "end"
---

## For you
A short report says which dispatch code to delete, keep or move into a proper tool, with the evidence for each. You decide before anything is removed.
## Why now
Dispatch has 13,169 lines of non-test code and 21,080 lines of tests inside a skill folder. 119 of the 407 commits to its scripts are fixes. On 2026-12-24, three of six skills tickets in flight (sk-xr6.95, sk-xr6.98, sk-xr6.99) fixed this machinery. Decided in sk-q-37b8a9b1ced9559a.
## Touches
A report covering every non-test file in `skills/dispatch/scripts/`, and the main functions of `launch.py`, `closeout.py` and `loop_record.py`. For each: what it protects against, whether that has happened, who calls it, and a verdict of delete, prose, keep or move.

It also covers the two verify skills in `.claude/skills/` and the upkeep they need, and recommends where surviving code should live.

While this ticket is in progress, the coordinator starts no new non-bug feature work on the dispatch scripts. Work already in flight finishes.
## Leaves alone
All code: this ticket deletes nothing. Bug fixes continue.
## How to check
- Every non-test script has a verdict with a ticket, commit or caller as evidence.
- The report gives the expected line count after the cuts and names the first three deletions, each small enough for one pull request.
- It says how the plan affects the foreman runner, which uses these scripts to carry out each step (`docs/specs/factory-runner.md`).
## Risk or cost
One research session, plus a pause on dispatch features. The later risk is deleting a guard that mattered, which is why each verdict needs evidence.
## Visual change
No

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
