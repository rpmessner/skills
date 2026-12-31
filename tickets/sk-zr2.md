---
id: sk-zr2
title: "Stop using build slots and limits in the skills"
type: chore
status: deferred
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-30
closed: null
close_reason: null
---

## For you
Agents stop asking docket for build slots, limits or check-ins.

## Why now
docket is removing those commands, and orient and dispatch would fail or give wrong advice when they call them.

## Touches
- Remove slot, build limit and capacity steps from dispatch, orient, tickets and the pi guard's tests.
- Say it plainly once: a ticket in Ready starts unless another ticket blocks it.
- Remove the coordinator starter's use of limits, or the starter itself if nothing uses it.

## Leaves alone
- Other dispatch and chat rules.

## How to check
- A search of the skills for docket capacity, docket slot and build limit finds nothing in use.
- orient runs cleanly against a docket without those commands.

## Risk or cost
Small. If it lands before docket's change, slots still work and agents simply stop asking for them.

## Visual change
No

## Details
Follows docket's design docs/specs/window-frame.md. Only shrink or delete scripts here.
