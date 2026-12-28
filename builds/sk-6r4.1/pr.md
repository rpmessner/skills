## Summary

Approved pull requests waiting in line are combined and checked once. If the check passes, they merge one pinned command at a time, and after each merge the queue checks that main is exactly the tree that was checked. A breaking PR is found with a few extra runs and goes back alone (sk-6r4.1, epic sk-6r4). Today eight approved PRs here each wait for their own full re-check.

```
closeout.py queue --gate
- per PR: trial-merge onto a growing base, run all gates (N PRs = N full runs)
+ trial_batch(): merge every candidate into one tree; conflicts aborted and noted
+ run the union of recorded gates ONCE; on failure gated_batch() splits to find the breaker
+ save .git/dispatch-queue.json (pinned heads, approvals, gates, expected tree after each merge)
+ print only the FIRST pinned `gh pr merge ... --match-head-commit` (never runs it)
closeout.py queue --next   (new)
+ check GitHub's merge commit = new main, parents = [recorded tip, pinned head], tree = checked prefix tree
+ recheck base, remaining approvals, gate plans and stops → print the next command, or "queue complete"
merge_queue.py  + HANDOFF table: checked → offered → verified → offered … → complete
```

## Evidence

- Red first: the old queue ran two separate cumulative trials where one combined run was expected, then printed all three commands at once.
- Focused CLI tests with a fake forge and a bare Git origin:
  - a three-merge handoff with one check run;
  - duplicate gates run once;
  - a breaker isolated within four probes;
  - a conflicting PR left out;
  - each of these stops the queue: base moved during gates, an approval changed, a gate plan changed, an unrelated base move that leaves the same tree, or a final merge with a different tree.
- `verify-merge-approval`: the new `CheckedQueue` model, 40 scenarios, accepts only the two valid continuations. All four new mutants are caught: wrong tree, wrong first parent, changed approval time, late base move.
- All eight repo gates pass (`builds/sk-6r4.1/gates.json`).

## Merge Danger

**Door:** two-way. `queue` without `--gate` still only lists, and solo `regate` plus `approved` is unchanged.

**Blast Radius:** the repo coordinator's merge queue in every repo that uses dispatch. Approval is unchanged: each PR still merges only by its own pinned command through the merge guard. GitHub can't pin the base, so a merge racing in between is caught by the next `queue --next` and stops the queue, but can't be undone by it. It edits `closeout.py` and the merge-approval model, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
