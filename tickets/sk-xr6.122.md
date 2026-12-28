---
id: sk-xr6.122
title: "Check that accepting a report or taking over a fix withdraws a stale finishing slot ask"
type: bug
status: closed
priority: 3
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: sk-xr6.91
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch fix/sk-xr6.122-stale-ask at 92306e924969 and worktree ~/dev/utils/skills-worktrees/sk-xr6.122-stale-ask kept."
stage: "review"
---

## For you
A build that's already been accepted, or whose fix the coordinator took over, no longer gets a new slot grant that then lapses.

## Why now
docket-nwi.66 (t805, 2026-12-27) traced 3 of 22 lapsed grants to a stale finishing request left after a report was accepted or a fix was taken over. sk-xr6.91 (closed) was meant to withdraw slot asks dispatch no longer needs, around republish.

## Touches
- Reproduce first: accept a report (`review-start` → pass → publish) and take over a fix (`docket doc takeover` / coordinator fix → publish), each with a pending finishing ask. Check whether the ask is withdrawn.
- Fix the path that leaves it (`launch.py` or `closeout.py`).

## Leaves alone
- Grant expiry.
- Asks still needed.

## How to check
After each path, `docket capacity --json` shows no waiting ask for the ticket and no grant arrives.

## Risk or cost
Small. If the fix lands in `closeout.py`, it's protected under the owner's pause until foreman's runner update.

## Visual change
No

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: fix/sk-xr6.122-stale-ask 92306e924969, reviewed and passed, not published. Worktree and branch kept.
