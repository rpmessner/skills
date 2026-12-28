# Review: sk-04s.8 at 18160f46 (base 06ffe736)

Coordinator review of the full diff (8 files, +130 −14), against foreman's conditions.

## Standards
- Fail-closed reads with tests for each failure shape. The mutants cover the new edge and row. No findings.

## Spec
- **Important, guard names conflict with sk-04s.9.** This branch renames the existing `review_required_or_visible` to `review_required` and adds `visual_review_skipped`. sk-04s.9 (`feat/sk-04s.9-stage-skips`, 1b01fec7, sent to foreman as the agreed list) keeps `review_required_or_visible` and adds `review_in_effect`/`review_skipped` and `try_it_applies`/`try_it_skipped`. Foreman must code every guard name (build_guards.ex, Runner.tla), and renaming an existing guard changes a definition foreman already has. Use sk-04s.9's names:
  - building → reviewing: `[review_in_effect, review_required_or_visible]` (no rename);
  - building → trying: `[review_skipped, visible, try_it_applies]`;
  - define `review_in_effect`, `review_skipped` and `try_it_applies` exactly as sk-04s.9 does (same docket field, same fail-closed rule), so whichever branch merges second resolves to identical text.
  sk-04s.9 owns the `[review_skipped, visible, try_it_skipped] → writing_pr` row; don't add it.
- Minor: the skipped line's stage field is fine. A closeout.md line about the visible skip is optional; leave it out.

## Risk
- The 59 test_go_state failures and the one test_closeout failure in your full run came from /tmp being 72% full (a docket trial), not load. That's fixed on main by PR 400 (sk-xr6.113), with the test_closeout half in sk-xr6.115. No rerun policy needed.

Verdict: send back for the guard names.
