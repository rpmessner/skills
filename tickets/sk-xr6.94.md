---
id: sk-xr6.94
title: "Fallback handles a Claude Code build that hits its usage limit"
type: feature
status: closed
priority: 2
parent: sk-xr6
blocked_by: ["sk-xr6.92"]
related: []
supersedes: []
discovered_from: sk-xr6.92
labels: []
created: 2026-12-23
closed: 2026-12-24
close_reason: "Merged in PR 358 at d4bdb0a7; approved at b0d9987"
stage: "end"
---

## For you
When a build running in Claude Code hits its own usage limit, `launch.py fallback` records the limit and moves the build to the next free model, the same as for Pi and agy builds. Today the coordinator has to do this by hand.

## Why now
sk-xr6.92 added Claude Code builds. Its `fallback` command has no action for Herdr app `claude-code`: such a build stops with "inspect stopped build". Claude Code's usage-limit text hasn't been seen yet, so sk-xr6.92 didn't guess at it.

## Touches
- `launch.py fallback`: a `claude-code` action that reads the limit message, marks the model limited, and restarts or tells the coordinator, as for agy.
- `model_fallback.refusal`, once the real message is captured.
- Tests built from a captured screen.

## Leaves alone
- Pi and agy fallback.
- How Claude Code builds start.

## How to check
- Take a captured Claude Code usage-limit screen as a fixture. `launch.py fallback <ticket>` on that build records `Usage limit`, marks the `claude:` model limited, and names the next model.
- `cd skills/dispatch/scripts && python3 -m unittest test_launch -k claude` passes.

## Risk or cost
Low. One new branch in `fallback`, driven by a real captured screen.

## Visual change
No
