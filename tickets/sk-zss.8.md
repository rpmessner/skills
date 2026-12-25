---
id: sk-zss.8
title: "README: merges follow the project type"
type: chore
status: closed
priority: 2
parent: sk-zss
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "Merged in PR 363 at 576e0235; approved at ed85c69"
stage: "end"
---

## For you
The README says how a pull request merges in each kind of project:
- production waits for your Approve;
- personal and prototyping merge on docket's typed verdict, with an Inbox notice and revert instructions;
- a records-only PR merges on its own rule.

Today the README says every PR waits for your Approve.

## How to check
- README's "From idea to merge" Publish row, and the coordinator line, name the three routes.
- Nothing else in the README changes.
- `python3 scripts/check.py` passes.

## Visual change
No
