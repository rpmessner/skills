# Review r2: sk-04s.11 at 2e199097

## Spec
- Fixed: gate receipts are back to base (`tip == head`, no carry), and the new gate-receipt test proves it.
- **Important: the tried-paths rule also applies to the review record.** `publish_skips_review` calls `review_covers_start(a, reviewed_head(entries, current))` for whatever `current` is: `review` for most builds, `try-it` for visible ones. `review_covers_start` now always computes `tried` and passes it to `record_walk`. So a review record goes stale whenever a clean base merge changes any path the build changed. In this repo almost every build touches `closeout.py` or `launch.py`, so nearly every publish after a base merge would refuse with REVIEW_REQUIRED and force a fresh review. The brief limited the rule to the try-it record.
  Fix: compute and pass `tried` only when the record is try-it's (pass the stage into `review_covers_start`, or decide in `publish_skips_review`). For review, `record_walk(..., tried=None)` behaves as on base. Add a test: a review record still covers the publish head after a clean base merge that changes a path the build changed.
- Accepted: a stale try-it refuses with TRY_IT_STALE instead of sending back. Try-it stays the current stage, so rerunning try-it is the path; the graph change isn't needed here.
- Minor, accepted: no publish-level TRY_IT_STALE test. The unit case covers the stale result.

## Standards
- The `changed_paths` and `record_walk` extraction is fine.

## Risk
- Today's code would block publishes broadly (see the Important finding). Fails closed, but it stalls the loop.

Verdict: send back for the Important finding.
