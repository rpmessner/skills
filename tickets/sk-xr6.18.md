---
id: sk-xr6.18
title: "Where a research build's stage log ends after the owner accepts its results"
type: decision
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-19
closed: 2026-12-19
close_reason: "Decided: A, add the edge (sk-q-6654e51cfa577617). Build work filed under sk-xr6."
---

## For you
Decide how a research build's stage log reaches end. Research reports go to your review (docket review report), not through publish, merge and integrate, and the factory graph only reaches close-out from integrate. Without an edge, a research build's log either stays open forever or ends off-graph, which the runner counts as a step the factory doesn't have.

## Why now
sk-1fi (retire without closing a research ticket) found it on 2026-12-19. The coordinator chose to leave the log at its current stage until this is decided. Adding a factory edge is an ask-first boundary.

## Touches
factory/factory.yaml (one new edge, for example review → close-out for research tickets, or a research flag on the existing graph), the stage-log model, and retire's end after docket's accept notice.

## Leaves alone
Code builds' flow; docket's review.

## How to check
After the decision, a research build retired after accept ends with an on-graph row, and tally reports 0 off-graph steps for it.

## Risk or cost
Small.

## Visual change
No

## Notes
- 2026-12-19 user: Owner picked A (sk-q-6654e51cfa577617): add a factory edge review → close-out, used only for research tickets, so a research build's stage log ends normally after Accept. Build work filed as its own ticket.
