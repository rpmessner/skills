---
id: sk-4v2
title: "Keep git for the records worth rereading"
type: epic
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-27
close_reason: "All tickets closed"
---

## For you
Build records stop cluttering every project. What git shows as changed is really changed, and only documents worth rereading are kept in history.

## Why now
The docket checkout showed 1,446 uncommitted changes, 1,423 of them build records. Real changes are hard to see.

## Touches
- How dispatch writes, publishes and clears build records

## Leaves alone
- Tickets staying as files in each repository
- Existing git history

## How to check
After a day of builds, git status in a main checkout lists only work that is waiting to be published.

## Risk or cost
Close-out reads some of these files to prove that checks passed, so each change keeps that proof working.

## Visual change
No

## Details
Whether tickets should get their own branch is a separate design ticket in docket.

Agreed in docket-q-491c792d846b3215. Measured in the docket checkout on 2026-12-25.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
- 2026-12-27 user: README check at epic close (coordinator, 2026-12-27): nothing changed for a reader. The four tickets cover which build records go into git: ~ paths, no gate logs, no pictures, and removing tilde_records.py. The README's Publish row already says pictures stay out of code and records PRs (via closeout.md), and it describes no record handling beyond that.
