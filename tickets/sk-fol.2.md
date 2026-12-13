---
id: sk-fol.2
title: "Rewrite orient over hc"
type: feature
status: in_progress
priority: 2
parent: sk-fol
blocked_by: ["sk-fol.1"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

## What to build

Spec decision 21. `orient` reads live state from `hc` and the app (`hc ls`, `herdr-app ls`), keeps its ready-ticket, unpushed-branch and stale-preview reads, and drops every systemd, board and tmux read. The shape of its output is the builder's choice.

## Interfaces

Consumes, from `dispatch`: the ticket-id label and coordinator parent on every build terminal.

## Acceptance

- [ ] Run while a dispatched build is live: it lists the build with its ticket and state.
- [ ] Its output and its instructions name no foreman unit, board or tmux window.
- [ ] With no builds running it says so plainly and still reports ready tickets and unpushed branches.
- [ ] The skills check script passes.

## Notes
- 2026-12-13 user: 2026-12-12 from the sk-fol.1 review: hc ls JSON does not print labels (it only filters by them with --label); labels are shown by hc get. orient must list builds with hc ls --label or read each with hc get.
