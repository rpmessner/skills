---
id: sk-xr6.6
title: "Formal check: nothing integrates without Approve on the current head"
type: task
status: open
priority: 2
parent: sk-xr6
blocked_by: ["sk-xr6.4"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-18
closed: null
close_reason: null
stage: "build"
---

## For you
The design pack recommends a formal check for the stage graph: no path reaches integrate unless the last Approve names the current head. Ryan starts create-formal-verification-skill on the built dispatch code; it leaves a repo-local verify skill.

## Why now
Phase 1 of the approved factory spec (sk-q-513162cfe0b2273f, breakdown sk-q-9336feedabb90a82). Spec: docs/specs/factory.md (pack: docs/specs/factory.design.md).

## Touches
A repo-local verify skill in skills.

## Leaves alone
The factory and dispatch behaviour.

## How to check
The verify skill runs and holds the property on the built code; breaking the head check in a scratch copy makes it fail.

## Risk or cost
Low; needs Ryan to start the skill.

## Visual change
No

## Details
Design pack, State section, Formal check.
