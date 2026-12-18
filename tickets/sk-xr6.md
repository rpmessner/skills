---
id: sk-xr6
title: "Spec: Open Factory Spec drives the work (phase 1)"
type: epic
status: open
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-18
closed: null
close_reason: null
---

## For you
Spec for making an Open Factory Spec (OFS 0.2.0) factory drive the work, as first asked on 2026-12-13. Phase 1: one shared factory in skills, which the coordinators follow as foreman, with every stage change logged in docket's build records. Draft: docs/specs/factory.md (uncommitted in the main checkout). Two questions are open (Q8 model source, Q9 side paths); see the docket question on this ticket. No build tickets until you approve the spec.

## Why now
The 2026-12-13 blueprint drifted into a file nothing reads, and switching builds to agy by hand cost 14 relaunches.

## Touches
The dispatch skill, launch.py model selection, the loop record, and a new shared factory folder.

## Leaves alone
Docket's code and ticket format, Herdr, chat sessions, and the coordinator name.

## How to check
You approve the spec; build tickets are filed from it, ending with a phase-2 spec ticket blocked by all of phase 1.

## Risk or cost
Changes where model defaults live (host file to factory). Product decision.

## Visual change
No

## Notes
- 2026-12-18 docket: Backlog: Created without an approved epic
