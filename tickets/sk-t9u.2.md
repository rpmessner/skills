---
id: sk-t9u.2
title: "dispatch: a launch command writes the brief skeleton, loop record and worktree, and starts the build"
type: task
status: in_progress
priority: 2
parent: sk-t9u
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

## Incident
Every launch on 2026-12-13 was a hand-typed script: worktree, base SHA, brief path, the standing rules pasted from memory, loop record, the hc run line, the startup check. Errors that came from typing it: a brief named test files that do not exist (sk-9ro.3); startup was confirmed inconsistently; standing rules drifted between briefs (the 'do not route around a guard' line appeared only after an incident).

## Build
skills/dispatch/scripts/launch.py <ticket> --name <build> [--also <ticket>...]: checks docket capacity; creates the worktree and branch with the ticket id in its name; resolves brief and report paths; writes the brief with the standing rules filled from one template file, and the task slots as named blanks (it refuses to start while one is blank); writes the loop record; runs hc run with labels and the owner variable; confirms native startup within 60 seconds; holds the second ticket of a two-ticket build.

## Acceptance
- [ ] Standing rules live in one file that the script and the skill both use
- [ ] Unit tests with fake hc and docket: refuses on no capacity, on an unfilled slot, on a default branch; records the address
- [ ] One real build launched with it

## Notes
- 2026-12-13 user: Found by the build: the dispatch skill's billing text names openai-codex/gpt-6-astra as the default, but every build on 2026-12-13 ran on openai-codex/gpt-6.3-astra (the owner's handoff). Told the build to keep the default in one place and set it to gpt-6.3-astra. All three names exist in pi.
