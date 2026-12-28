---
id: sk-6r4
title: "Approved pull requests merge sooner"
type: epic
status: closed
priority: 2
parent: null
blocked_by: []
related: ["sk-xr6"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-28
close_reason: "All five tickets closed; sk-6r4.3-.5 stopped for good under f3f641ac5b40 (scripts being deleted in sk-biw). No README change for a reader."
---

## For you
Work you have approved merges in minutes, not hours, when several pull requests are waiting.

## Why now
On 27 December five approved pull requests in docket and eight in skills waited in line, because each one reruns every check after the one before it merges.

## Touches
- How approved pull requests are tested before they merge

## Leaves alone
- What you approve
- The checks themselves
- The order rules in closeout.md

## How to check
On a day with five approved pull requests waiting, they merge after one full check run, not five.

## Risk or cost
Medium. It changes `closeout.py`, so you approve each pull request.

## Visual change
No

## Details
Two parts, which can be built in either order.

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
