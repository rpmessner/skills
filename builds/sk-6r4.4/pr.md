## Summary

One approved pull request that isn't ready no longer stops the combined merge queue. A PR mid-republish, or with gates recorded for another head, or whose origin ref is behind, is skipped with a note, and the rest are checked and merged (sk-6r4.4). docket's first queue run refused everything because one PR was republishing.

```
merge_queue.QUEUE
- (candidate, approved) → queued
+ (candidate, approved) → approved [check-readiness]
+ (approved, ready)     → queued   [order]
+ (approved, not-ready) → skipped  [print-skip]
closeout.py candidates
+ readiness: idle publish/gate lock (non-blocking probe), gates for this head, origin ref at the head
+ not ready → "skip <ticket> <url> <head>: <reason>", continue
  queue --next unchanged: still refuses if a checked entry changes
```

## Evidence

- Red first, at the real CLI with a fake forge and bare origin: one approved PR without a receipt made the whole queue refuse with 'missing gates'. The origin-behind and held-lock cases also failed first.
- 26 queue CLI tests pass:
  - two survivors are checked together and the first merge is offered;
  - an older receipt, a behind or missing tracking ref, and a held lock are each skipped;
  - the all-ready flow is unchanged;
  - `--next` refuses a lost receipt.
- All eight repo gates pass (`builds/sk-6r4.4/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** the repo coordinator's `closeout.py queue` in every repo. PRs that would have refused the run are now skipped and named. Approval, the batch check and the merge handoff are unchanged, so a skipped PR is never merged. It edits `closeout.py` and the merge-approval guide, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
