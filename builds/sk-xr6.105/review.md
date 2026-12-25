# Review: sk-xr6.105 (coordinator self build)

## Spec
- Takeover in `closeout.md` now says that for a sent-back fix you log `--to review`, which is the factory's `sent_back` row from `awaiting_approve` to `reviewing`. Then commit the fix and run `review-start`. `--to correct` is only for fixes found during review. This would have kept sk-78y's 2026-12-25 takeover on the graph (sk-4p5).

## Standards and risk
- One sentence. `check.py` passes.

Result: pass.
