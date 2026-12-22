---
id: sk-xr6.35
title: "Retire a spec build whose ticket became the epic"
type: bug
status: in_progress
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-20
closed: null
close_reason: null
stage: "merge-approval"
---

## For you
After a spec PR merges, its build retires cleanly even when to-tickets turned the spec ticket into the epic. The epic stays open for its children.

## Why now
2026-12-20, docket coordinator, docket-p9m.19:
- 'closeout.py retire T --keep R --waits-on CHILD' fails at the ticket step, because docket refuses a hold on an epic ('hold requires a ready approved ticket').
- '--close' would close the epic.
The coordinator removed the worktree and deleted the merged branch with -d by hand.

## Touches
closeout.py retire: when the ticket is an epic whose open children came from this build's spec, clean up the worktree, branch and terminal, end the stage log, skip the hold and leave the epic open. Detect this from docket's type and children, or use an explicit flag; pick one and justify it. closeout.md's spec close-out step.

## Leaves alone
Docket's hold rules.

## How to check
A CLI test: a spec build whose ticket is now an epic with open children retires; its worktree and merged branch are gone; the epic is still open with no hold; the stage log ends on the graph. A code ticket's retire is unchanged.

## Risk or cost
Small.

## Visual change
No

## Notes
- 2026-12-21 user: 2026-12-21 coordinator t5c8: claimed for the existing build t4tw (inherited; report at d152f3e/fa03cd4, no PR, conflicts with main in closeout.py and closeout.md). Merge round sent; review follows its report.
