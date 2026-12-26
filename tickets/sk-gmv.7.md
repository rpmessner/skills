---
id: sk-gmv.7
title: "README names the script rule at sk-gmv close"
type: chore
status: closed
priority: 2
parent: sk-gmv
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 387: README's Add or change a skill names the script rule."
stage: "end"
---

## For you
The README tells contributors when a skill may add a script, so the epic's leaner dispatch stays lean.

## Why now
Epic sk-gmv (keep skills lean) closed its last child, sk-gmv.4, on 2026-12-25. The house rule is that the README is updated at epic close. Of the epic's changes, only the script rule in `skills/principles/references/build-the-lever.md` (sk-gmv.1) changes what a reader needs. The deleted scores, capture checks and worktree move were never in the README.

## Touches
- `README.md` → "Add or change a skill": one step saying to write prose by default and add a script, or a check in one, only for one of the four reasons in the script rule, linked.

## Leaves alone
Everything else in the README.

## How to check
- The step links `skills/principles/references/build-the-lever.md#the-script-rule`.
- `python3 scripts/check.py` passes.

## Risk or cost
Docs only.

## Visual change
No
