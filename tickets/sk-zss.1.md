---
id: sk-zss.1
title: "Factory merge-types table and protected paths; stage log records the head"
type: task
status: open
priority: 2
parent: sk-zss
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-19
closed: null
close_reason: null
stage: "build"
---

## For you
The shared factory defines the merge types (production, personal, prototyping) and the always-protected paths in one table, and every stage-log move records the pull request head it was made at, so docket can tell whether the gate and review passed at the current head.

## Why now
First ticket of the approved merge-types spec (sk-zss; docs/specs/merge-types.md, decisions 1-4, 6, 9, 10; pack docs/specs/merge-types.design.md, Data).

## Touches
factory/factory.yaml (an x-house merge-types table: per type owner_approve, review, gate; plus the default protected paths agents/claude-hooks/, pi/house-guard/, factory/, .factory/), the factory check (validates the table, and that factory/ itself is listed as protected), and the loop record's stage log (a head SHA on build→review and review→publish moves).

## Leaves alone
docket's verdict (docket ticket for sk-zss decision 8); guards; dispatch's review skip.

## How to check
The factory check passes with the table, and fails when a type lacks a field or factory/ is missing from the protected paths. A build's loop record shows the head SHA on its review and publish moves; older records without it still parse. Tests cover both.

Interfaces: produces the merge-types table (name → owner_approve, review, gate) and the stage-log `head` field, consumed by the docket verdict ticket.

## Risk or cost
Small.

## Visual change
No
