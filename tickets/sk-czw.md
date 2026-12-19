---
id: sk-czw
title: "closeout: tip-merge a coordinator's open PR, and accept docket's approval_carried"
type: feature
status: open
priority: 2
parent: null
blocked_by: ["docket-p9m.8"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-19
closed: null
close_reason: null
---

## For you
When a PR's base moves while it waits for your Approve, the coordinator brings it up to date with one command, and your approval carries across that clean merge, so you don't approve the same change twice.

## Why now
Owner-approved merge-strategy spec in docket (docket docs/specs/merge-strategy.md, decisions 11 and 23; breakdown approved in docket-q-d8480292c2152481), asked for by docket's coordinator 2026-12-19. Docket-p9m.8 defines the carried approval; docket-p9m.12 (the live-week measurement) depends on this ticket.

## Touches
- (a) closeout.py: a tip-merge command for a coordinator's open PR. It merges the base tip with --no-ff and no edits, reruns the repo's gate at the merged head, and pushes the branch. When git stops (conflict) or the gate fails, it aborts the merge and sends the build a round. It refuses a PR that is only behind (no conflict and nothing failing), which needs no merge.
- (b) closeout.py approved: accepts docket's new reason approval_carried (field approved_head, the head the owner approved before the carry), and prints docket's blocked reason (field blockers) as a refusal with its blockers.
- closeout.md for both; verify-merge-approval model and mutants for (b).

## Leaves alone
docket, the merge guard hook (dotfiles) unless docket's reason requires it (then route there), the publish flow.

## How to check
Tests: tip-merge on a clean base move merges, reruns gates, pushes; on a conflict or a failing gate it aborts, pushes nothing and sends a round; on a PR only behind it refuses. approved accepts approval_carried at the pinned head and refuses blocked with the blockers listed. verify-merge-approval check and mutants pass. Dispatch suites pass on both Pythons.

## Risk or cost
Medium: it touches the approval path. verify-merge-approval is required.

## Visual change
No

## Notes
- 2026-12-19 docket: Backlog: Created without an approved epic
