---
id: sk-04s.19
title: "A visible build whose design step settings skip can publish"
type: bug
status: closed
priority: 1
parent: sk-04s
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Merged in PR 423: visible builds whose design step settings skip can publish"
stage: "end"
---

## For you
A visible build whose project settings skip the design step publishes, instead of launching fine and then being refused at publish.

## Why now
Found on 2026-12-27 by foreman's fm-0v5.38 build (via t807), and I checked the code. When settings skip design, `launch.py` (around line 2463) calls `check_approval(design, tickets, …, skipped=[ticket])`. `closeout.py` `publication_design` (around lines 612–623) calls `check_approval(a.design, a.tickets)` with no `skipped`. A design-labelled visible ticket with `Design: None` therefore launches, then publish refuses before the gates: 'design label and TICKET QUESTION PROPOSAL OPTION must agree'. Foreman's runner will drive skills through this path. sk-04s.9 added design skip by settings.

## Touches
- `closeout.py` `publication_design`: pass the same `skipped` launch uses, worked out the same way (from the build's recorded design-skip decision or the rule copy, not re-guessed). Share launch's helper if one exists.
- Tests.

## Leaves alone
- When design is skipped (sk-04s.9's settings rule).
- Builds whose design isn't skipped.

## How to check
A visible, design-labelled ticket skipped by settings, with `Design: None`: launch accepts it, and publish passes the design check and goes on to the gates. The same ticket without the skip is still refused at publish.

## Risk or cost
Small. It edits `closeout.py` (protected under the pause plan), but it unblocks project settings.

## Visual change
No
