---
id: sk-xr6.100
title: "Dispatch names docket slot withdraw for an unneeded finishing slot"
type: chore
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "PR 368 merged: go-queue.md Slots names docket slot withdraw for an unneeded finishing ask."
stage: "end"
---

## For you
When a coordinator no longer needs a finishing slot it asked for (a fix round, resume, step-up, after-pick or design round), it takes the ask back with `docket slot withdraw <ticket> <job>` instead of holding the ticket or letting the grant lapse.

## Why now
Docket shipped `docket slot withdraw` in docket-nwi.53 (PR #595, 2026-12-24). Until now dispatch said to hold a ticket rather than redeem a grant it didn't need. A hold drops the grant, but the job can come back when the hold releases (sk-zss.5's grants kept coming back this way), and a grant left unused lapses and pauses new grants for the project. The docket coordinator left it to us whether dispatch names the verb.

## Touches
- `skills/dispatch/go-queue.md` → Slots: one sentence. An unneeded waiting or granted finishing ask is withdrawn; a redeemed one uses `slot launch-failed`, or `slot release` for a self build.
- Where dispatch says to hold a ticket for an unneeded grant, point to the withdraw sentence instead.

## Leaves alone
`launch.py` and the other scripts (per sk-gmv.1's rule, a short command is prose), docket, and new-build slot waits.

## How to check
- `go-queue.md` names `docket slot withdraw` in Slots, and no dispatch file still tells the coordinator to hold a ticket only to drop a grant.
- `python3 scripts/check.py` passes.

## Visual change
No
