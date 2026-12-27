## Summary

After the coordinator fixes a sent-back PR itself, `launch.py review-start` now records the review at the new head, so republishing works the first time. On 2026-12-25 three republishes (PRs 386, 383 and 385) stopped at "no review recorded for this head". `review-start` returned at once whenever the stage was already review, and the documented steps left it there.

```diff
 launch.py
-  review_start: stage review → return
+  review_start: stage review and same head → return; head moved → review → correct → review at the new head
+  FACTORY_STEPS ('review-start', 'review'): ('correct', 'review')     # both edges already in factory.yaml
 closeout.md  Takeover sentence matches
```

Tickets: sk-xr6.112

## Evidence

- **Tests:** a fix commit then `review-start` → the last stage entry is at the new head, docket shows review, and running it again changes nothing. Red before the fix. The same-head case leaves the loop untouched.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- `review-start` for builds already in review.
- The stage log stays on the factory's graph, and the model check covers the new row.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
