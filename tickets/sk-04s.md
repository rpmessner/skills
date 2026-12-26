---
id: sk-04s
title: "Builds follow docket project settings, part one"
type: epic
status: open
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: null
close_reason: null
---

## For you
Builds follow the settings you choose for a project: which stages run, who picks the design, and when they wait for you.

## Why now
Docket's new project settings do nothing until the scripts that run builds read them.

## Touches
- Close-out, launch and the stage log
- The shared stage table and the list of protected files

## Leaves alone
- Projects that have not moved over to settings
- Checks, releases and notices, which come later

## How to check
On a scratch project, turn review off for non-visual changes and start a ticket. Its history says review was skipped by settings.

## Risk or cost
These scripts run every build in every project, so today's behavior is compared before and after.

## Visual change
No

## Details
The skills half of docket's project settings, part one. The main epic is in docket.

Spec: docket `docs/specs/project-settings.md`. Design pack: docket `docs/specs/project-settings.design.md`. Both approved in docket-q-b9f60f3566fe6a31; this breakdown in docket-q-8d5e012a7f6c8fcb.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
- 2026-12-25 user: Owner answered sk-q-cd6af2100964ace0 (2026-12-25): give docket-n0r.2 and docket-n0r.3 Go in docket now; skills builds sk-04s.2 (after n0r.2) and sk-04s.3/.4 (after n0r.3) follow as each lands.
