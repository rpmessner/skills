# Review: sk-xr6.112 at 3f735d6

## Spec
- `review_start` in stage `review` now compares the branch head with the head of the current review: the latest review check, otherwise the review stage entry's head or its `branch HEAD` evidence. Same head is a no-op, as before. A moved head logs `review → correct → review` at the new head. That's the sequence that worked by hand three times on 2026-12-25.
- It's data-driven, through the one new `FACTORY_STEPS` row `('review-start', 'review'): ('correct', 'review')`. Both edges already exist in `factory.yaml`, and the TLA table was regenerated. The stage-log check and mutants pass.
- The `closeout.md` Takeover sentence now matches the code.
- The moved-head test was red before the fix; the same-head test shows no change.

## Standards and risk
- Shared dispatch code. In stage `review`, `review-start` now needs the worktree, where it used to return at once. A coordinator fix always has one.
- Siblings sk-04s.3 and sk-04s.4 edit `launch.py` nearby. Publish will merge.

Result: pass.
