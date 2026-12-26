---
id: sk-xr6.109
title: "Merge order puts work that unblocks other tickets first"
type: chore
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 389: closeout.md states a merge order that puts work unblocking other tickets first."
stage: "end"
---

## For you
Approved work that unblocks other tickets merges first, so a busy machine doesn't leave the whole board waiting behind work that unblocks nothing.

## Why now
On 2026-12-25 the coordinator ran publishes and regates one full test pass at a time, in arrival order (20 to 60 minutes each). PR 382 (sk-04s.1) and sk-04s.2 blocked docket-n0r.3, which blocks docket-n0r.4 to .10. They queued behind PR 386, PR 383 and other regates that unblock nothing. Only 1 of 15 slots was building, and the owner asked "are we stalled again?". docket-chat's instruction 56375b6797f3 reordered it by hand.

## Touches
- `skills/dispatch/closeout.md` → the merge-order rule (today: already-gated first, cheap docs regates next, heavy ones serially). Add: among heavy runs, put first the ticket whose merge unblocks the most open tickets across repos (`docket show <id> --json` → blocking, including `foreign_blockers` in other repos), and approved merges before publishes awaiting Approve.
- Optional: a small read in `go-state.py`, or a `docket` query, that lists open PRs and pending publishes with their unblock count. Say if docket should own it.

## Leaves alone
- One full test pass at a time, the machine's limit.
- The rule to regate before a merge.

## How to check
- `closeout.md` states the order.
- Replaying 2026-12-25 with the rule puts PR 382's regate and sk-04s.2's publish before PR 386 and PR 383.

## Risk or cost
Docs, plus an optional read.

## Visual change
No
