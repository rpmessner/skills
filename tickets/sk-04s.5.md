---
id: sk-04s.5
title: "Run a project’s own steps before the pull request and after the merge"
type: feature
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.3"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-27
close_reason: "Merged in PR 405: a project's own steps run before the pull request and after the merge"
stage: "end"
---

## For you
Nothing changes by itself. Builds can run a project's own commands before the pull request opens or after the merge.

## Why now
Docket's screen for adding steps should only appear once builds actually run them.

## Touches
- Close-out, which runs the steps and records how each went

## Leaves alone
- Projects with no steps of their own
- Installs that are written instructions today

## How to check
On a scratch project, add a step that fails before the pull request: it does not open and the build is told why. A step that fails after the merge keeps the merge and leaves the ticket open.

## Risk or cost
A slow command holds up close-out, so every step has a time limit.

## Visual change
No

## Details
Decisions 13, 14, 16 (install as a step).

Consumes: custom steps from docket's answer: name, point, command, time limit.

- [ ] Running out of time is a failure and stops the command
- [ ] A changed command counts as looser: running builds keep the one they started with

Spec: docket `docs/specs/project-settings.md`. Design pack: docket `docs/specs/project-settings.design.md`. Both approved in docket-q-b9f60f3566fe6a31; this breakdown in docket-q-8d5e012a7f6c8fcb.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
