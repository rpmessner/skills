---
id: sk-xr6.7
title: "Spec phase 2: the Elixir runner as foreman"
type: task
status: open
priority: 2
parent: sk-xr6
blocked_by: ["sk-xr6.1","sk-xr6.2","sk-xr6.3","sk-xr6.4","sk-xr6.5","sk-xr6.6"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-18
closed: null
close_reason: null
---

## For you
Write the phase-2 spec: a deterministic runner in Elixir (OTP supervisors, timed state machines) takes over the routine paths the phase-1 stage logs show, with agents and Ryan keeping judgment and gates. Start only after the 10-build bar (spec decision 6).

## Why now
Phase 1 of the approved factory spec (sk-q-513162cfe0b2273f, breakdown sk-q-9336feedabb90a82). Spec: docs/specs/factory.md (pack: docs/specs/factory.design.md).

## Touches
A new spec in skills; no code.

## Leaves alone
Phase-1 behaviour.

## How to check
A spec approved by Ryan with its design pack, naming which paths move to the runner from the tally's evidence.

## Risk or cost
Product decision; Ryan runs /tight-spec for it.

## Visual change
No

## Details
Spec decisions 1, 6 and 7.
