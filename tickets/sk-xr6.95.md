---
id: sk-xr6.95
title: "Regate the next pull request in line when main moves, before the owner approves it"
type: task
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: ["sk-xr6.92"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-23
closed: 2026-12-25
close_reason: "Merged PR 359 (9f6a595): approved refuses a receipt from an older base, the next PR regates early when main moves, and the merge-approval model no longer fsyncs."
stage: "end"
---

## For you
When you approve the next pull request in line, its gates have usually already passed against current main, so it can go in right away.

## Why now
On 2026-12-23 skills pull request 350 opened at 5:27 PM EST and 348 went into main seconds later. The gates on 350 were rerun only after the approval at 8:20 PM, a run of about 26 minutes while 9 of 10 build slots sat empty. The owner answered sk-q-a6bb07b22daf3c17: "File it, next in line only".

## Touches
- `skills/dispatch/closeout.md`: when main moves, run `closeout.py regate` on the next pull request in line while it waits for the owner. The coordinator decides which one is next, by its merge order.
- `closeout.py`, only if regate can't run before approval or its receipt can't be reused after it. Check that first.

## Leaves alone
The approval rules, the check at merge time that the base still matches, and pull requests further back in line.

## How to check
- Main moves while two pull requests wait: only the next in line is regated, and only once for that base.
- The owner then approves with main unchanged: it goes in without another gate run.
- Main moves again, or during the run: the old receipt is not accepted.
- The regate fails: the coordinator is told before the owner approves.

## Risk or cost
More machine time: up to one full gate run each time main moves, one at a time. Some runs are wasted if main moves again.

## Visual change
No

## Notes
- 2026-12-25 user: [instruction 38a1c8d9f357] Three builds hold slots with no agent in their terminal since the reboot: t7r4 (sk-xr6.95), t7vp (sk-78y) and t7xk (sk-nrc) are bare zsh prompts. Your last summary lists the PR 359 fix round as building, but it is not: your two messages to t7r4 landed at the shell prompt. Please verify, recover the sk-xr6.95 fix round, and free the slots sk-78y and sk-nrc hold if their remaining work is only publish and merge (sk-78y publish is running in t80j now, do not disturb it). sk-gmv.4 is waiting for a slot. Constraint: keep all committed and uncommitted work in the three worktrees.
- 2026-12-25 user: [instruction 38a1c8d9f357 acting] reading t7r4, t7vp, t7xk; recovering per recovery.md
- 2026-12-25 user: [instruction 38a1c8d9f357 done] Verified t7r4, t7vp, t7xk were bare zsh shells. sk-xr6.95: recovery logged, t7r4 stopped, resume had no session id, restarted fresh in t80w at 612cabf (worktree kept). sk-78y and sk-nrc: recovery logged, t7vp and t7xk stopped, slots freed; their publish and regate run in t80j. No worktree files touched.
