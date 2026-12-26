---
id: sk-04s.2
title: "Save each build’s rules and accept merges allowed by settings"
type: feature
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-n0r.2"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 390: launch.py records docket settings rule-copy at prepare and refills it at the next round. Close-out's half is sk-04s.6."
stage: "end"
---

## For you
Nothing changes for you by itself. Builds save a copy of the rules they started with, and close-out understands merges allowed by settings.

## Why now
Close-out has to know the new answer before docket starts giving it, or approved work would stop.

## Touches
- Launch, which asks docket to save the build's rules
- Close-out, which accepts the new reason and shows it

## Leaves alone
- Merges that wait for your Approve today
- Projects that have not moved over

## How to check
Start a build in a scratch project: its rules copy exists and does not change when the settings do.

## Risk or cost
A mistake could stop close-out in every project. Reasons it does not know are still refused.

## Visual change
No

## Details
Decisions 38, 41, 46, 49.

Consumes: docket's command that saves a rule copy, and the verdict's new reason. Produces: a rule copy for every new build.

- [ ] A build with no copy needs the owner's Approve
- [ ] Builds already running when a project moves get a copy of that day's rules
- [ ] The merge uses the exact commit docket named

Spec: docket `docs/specs/project-settings.md`. Design pack: docket `docs/specs/project-settings.design.md`. Both approved in docket-q-b9f60f3566fe6a31; this breakdown in docket-q-8d5e012a7f6c8fcb.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
- 2026-12-25 user: Split 2026-12-25 (owner, sk-q-1d6c0056e8976868): sk-04s.2 is now the launch half only (save each build's rule copy; running builds get that day's rules). The close-out half moved to sk-04s.6, blocked by docket-n0r.3.
