# Review: sk-04s.12 at 149e7288 (base 69924057)

## Spec
- Approve: covered by sk-04s.6's `settings_allowed` path (merged). Docket decides when Approve is needed, and skills accepts only with a saved rule copy. The existing verify-merge-approval mutants catch `settings_allowed` without a rule copy, and from `approved --pull`. Tests (b) and (c) confirm a risky merge waits and no rule copy needs Approve. No new merge-path code, so no new mutants needed.
- Install: `install_skip` needs a saved rule copy, an install row in docket's answer, applies false and value never or risky. Every doubt means install runs (the safe direction). Fine.
- Minor, can't fire yet: docket's `repo rules` answer has no `install` row (no install stage in its enum), so the skip never fires in production. The coordinator asks docket for the row.
- Minor: the skip logs a `skipped` event with `skipped=install`, but install isn't a factory stage. It's an effect at integrate (factory.yaml `install`, `install_failed`). Foreman's watcher must accept that event. The coordinator tells t807. No `install.json` is written on a skip; nothing in skills reads it.

## Standards
- Small and fail-closed toward running the install. No findings.

## Risk
- loop_record's SKIPPABLE_STAGES gains `install`. verify-factory-stage-log passes.

Verdict: pass. No Critical or Important findings.
