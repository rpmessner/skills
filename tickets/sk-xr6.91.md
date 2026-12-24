---
id: sk-xr6.91
title: "Dispatch withdraws a slot ask it no longer needs, instead of letting grants lapse or launch-failing them"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-23
closed: 2026-12-24
close_reason: "Merged in PR 356 at 298d25e; approved at 877ff40"
stage: "end"
---

## For you
A slot request that dispatch no longer needs is withdrawn the moment it stops being needed. Skills stops going Paused with "grant ran out unused", and no repeating grants show for work that is already done.

## Why now
Owner request, 2026-12-23. `launch.py` asked docket for a `fix_round` slot for sk-xr6.78 (PR 343) during tip-merge. The coordinator then resolved the conflict by hand and republished, so the round was never needed.

Docket kept granting it. Each unused grant lapsed after 10 minutes and paused skills (docket `slots/pause.rs`). Returning a redeemed grant with `slot launch-failed` re-queued it (`slots/lifecycle.rs`: Launching + LaunchFailed → Waiting), which produced two grants. Only a hold, losing Go or parking (Left) drops a waiting ask today.

## Touches
- dispatch's slot handling in `skills/dispatch/scripts/launch.py` (`slot_ask` and its callers) and `closeout.py` (tip-merge, republish), plus their tests.
- When a fix round, resume, step-up or after-pick ask is no longer needed (the PR head moved by another route, the ticket was republished, merged or closed, or the coordinator chose another path), dispatch withdraws the ask with docket's withdraw command from docket-nwi.53.
- Until that command exists, dispatch holds the ticket (waits on its PR) instead of letting the grant lapse or launch-failing it.
- The coordinator docs say never to launch-fail a grant that was not needed.

## Leaves alone
- Docket's slot engine. docket-nwi.53 adds the withdraw command there.
- Asks that are still wanted.

## How to check
- A dispatch test with a fake docket: ask `fix_round`, then republish by another route. Dispatch calls withdraw (or holds before nwi.53) and never calls launch-failed for it.
- Live check: the next hand-resolved tip-merge leaves no grant behind in `docket capacity --json`, and the window shows no "grant ran out unused" for that ticket.

## Risk or cost
Small. Withdrawing an ask that is still wanted would delay that build, so withdraw only on the listed events.

## Visual change
No

## Details
Depends on docket-nwi.53 (withdraw a finishing slot ask). Two related docket behaviours are not covered here:
- a lapsed grant that the coordinator refused for a recorded reason still pauses the project;
- a slot read from the main checkout by a non-coordinator session (owner-chat) counts as the coordinator's read, lifts the pause and triggers the next grant.
