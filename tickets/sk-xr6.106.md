---
id: sk-xr6.106
title: "Factory row: an approved merge whose gates are stale regates, then merges"
type: task
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged PR 381: factory rows 27a/27b record approval_gates_stale, so stale gates at approval send the build to regate instead of holding it."
stage: "end"
---

## For you
When main moves after you approve a PR, foreman's runner can regate the PR and merge it itself, instead of holding it for a coordinator.

## Why now
On 2026-12-25, during the runner's first live drive of skills, `closeout.py approved` refused sk-cmw ("missing gates; run closeout.py regate") and sk-gmv.5 ("gates ran against another base"). The factory table has no row for an approved merge that needs a regate, so the runner could only hold both as `missing-rule` (reported by t807, foreman).

## Touches
- `factory/factory.yaml` → rows from `awaiting_approve` (or `merging`): a world event for "approved, but the gates are stale or missing", with a regate effect, followed by `approved` again.
- `.claude/skills/verify-factory-stage-log` and its mutants, for the new row.

## Leaves alone
- `closeout.py approved` and `regate` behaviour.
- Approval itself: Approve still names the head, and a regate never changes the head.

## How to check
- `verify-factory-stage-log/check.py` passes with the new row, and a mutant that drops it fails.
- Replaying sk-gmv.5's 2026-12-25 refusal against the table yields the regate step, not a missing rule.

## Risk or cost
Shared flow table: changing `factory.yaml` pauses foreman's runner until its pin is updated. Foreman's runner has to implement the new effect too.

## Visual change
No
