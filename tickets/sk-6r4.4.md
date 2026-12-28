---
id: sk-6r4.4
title: "The merge queue skips an approved pull request that is mid-republish instead of refusing the batch"
type: bug
status: closed
priority: 1
parent: sk-6r4
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch fix/sk-6r4.4-queue-skip-unready at 940f8b9a9edb and worktree ~/dev/utils/skills-worktrees/sk-6r4.4-queue-skip-unready kept."
stage: "review"
---

## For you
One approved pull request that's being republished no longer stops the combined merge queue. It's left out with a note, and the rest are checked and merged.

## Why now
The docket coordinator (t805) found this on 2026-12-27, on the queue's first run on docket. `closeout.py queue` refused the whole queue with 'missing gates; run closeout.py regate docket-n0r.9'. PR #633 still had an Approve for its current head, but it was republishing after a merge round, and publish deletes `gates.json` before rerunning the gates. In `closeout.py` `candidates`, `require_gates(item, item.head)` and the 'PR head differs from origin' `require` raise for the whole run, where they should skip that one item.

## Touches
- `closeout.py` `candidates` (and `merge_queue.QUEUE` if it needs a state): treat these as 'not ready', skip with a printed note naming the PR and why, and go on:
  - no gate receipt for the head;
  - gates recorded for another head;
  - local origin ref not at the PR head;
  - publish lock held for that ticket, if detectable.
- `queue --next` keeps refusing on any change to an already-checked entry. That part is unchanged.
- `closeout.md`, tests.

## Leaves alone
- Approval checks: an unapproved or stale-approval PR is still not merged.
- The batch check, bisection and handoff (sk-6r4.1).

## How to check
Three approved PRs, one with `gates.json` removed (mid-republish). `queue --gate` prints a skip line for that one, checks the other two together and offers the first merge. With all three ready, behavior is unchanged.

## Risk or cost
Small. It edits `closeout.py` under the sk-6r4 epic's Go.

## Visual change
No
