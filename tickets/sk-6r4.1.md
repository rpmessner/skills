---
id: sk-6r4.1
title: "Approved pull requests are tested together in one run"
type: feature
status: closed
priority: 2
parent: sk-6r4
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Merged in PR 419: approved pull requests are checked together in one run"
stage: "end"
---

## For you
Approved pull requests that wait in line are combined and checked once. If the check passes, they all merge.

## Why now
On 27 December five approved pull requests in docket and eight in skills waited in line, because each one reruns every check after the one before it merges.

## Touches
- `closeout.py queue --gate`
- The merge queue's states

## Leaves alone
- Approval: each pull request still needs yours, at its exact commit
- Pull requests that conflict, which go back to their build

## How to check
With three approved pull requests waiting, one check run is followed by three merges. With a broken one among them, only that one goes back and the others merge.

## Risk or cost
Medium. A fault could merge something untested, so the merged result must be exactly the code that was checked.

## Visual change
No

## Details
Today `queue --gate` runs the full gates once per pull request, on a growing trial merge (`trial_merge` in `queue`), so five pull requests still cost five runs.

- [ ] Merge all candidates into one trial tree and run the union of their gates once
- [ ] On failure, find the pull request that breaks it with as few runs as possible, note it, and pass the rest
- [ ] A candidate that does not merge cleanly is left out and noted
- [ ] After the last merge, main has the same tree as the one checked; stop if it differs
- [ ] If main moves or an approval changes during the run, nothing merges
- [ ] Extend the `verify-merge` or factory model if the queue's states change

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
