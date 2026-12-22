---
id: sk-xr6.71
title: "Retire a discarded design round whose ticket was already closed"
type: bug
status: in_progress
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-21
closed: null
close_reason: null
stage: "review"
---

## For you

A design round whose ticket was closed while it ran ("already fixed on main, nothing to pick") retires cleanly with `retire --design-round --discard-design-branch`, instead of stopping halfway and leaving its worktree and branch.

**What happened**

Reported by the docket coordinator (t5cg) on 2026-12-21: docket-xg4.41's design round found main already shows the case correctly (pull request 502), so they closed the ticket with that reason. `closeout.py retire docket-xg4.41 --design-round --discard-design-branch` then failed with `failed at ticket docket-xg4.41: unexpected status for docket-xg4.41: closed`, after `check_retire` and `sync_main` had completed. The worktree and branch stay until this lands.

**Why it fails**

`ticket()` in `closeout.py` requires a design-round ticket to be `open` or `in_progress` (it reopens an `in_progress` ticket for the pick). A closed ticket has nothing to reopen, but the check refuses it.

**Wanted**

- With `--design-round --discard-design-branch`, accept a `closed` ticket: leave it closed and untouched, and run the rest of the retire (previews, terminals, worktree, archive the branch, log `retired design round`).
- Check the status in `check_retire`, before any step changes anything, so a refusal never stops halfway.
- Without `--discard-design-branch`, a closed ticket still refuses, with a message that names `--discard-design-branch`.

## How to check

- CLI test with real Git and fake docket and hc: a design round whose ticket is closed retires with `--design-round --discard-design-branch`; worktree gone, branch archived, ticket still closed, stage log ends on the graph.
- The same without `--discard-design-branch` refuses at `check_retire` with nothing removed.
- Existing design-round retire tests pass, and the dispatch gates pass.

## Visual change

No
