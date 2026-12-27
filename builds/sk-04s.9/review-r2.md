# Review r2: sk-04s.9 at b75daec1

## Spec
- Item 1 fixed: launch logs the design skip for a visible ticket whatever the pickup. It has tests for `unclaimed` with design never, and for design applying.
- Item 2 fixed: `log_publish` is reverted on the existing building row, and both building → writing_pr rows have the same effects.
- Docket's answer is applied: `visual only` is never a settings skip, and a test covers it.
- Minor, in the report only: the guard table describes `review_in_effect` as "a review is started for this head". The agreed definition, sent to foreman, is `not review_skipped` from the same docket read (fail closed → true), and sk-04s.8's x-runner header comment states it that way. The code matches the agreed definition, so nothing changes in the branch.
- Minor, left open: the skips check only the launch's own ticket in a multi-ticket build.

## Standards
- No findings.

## Risk
- Factory table change: foreman codes `design_applies`, `design_skipped`, `try_it_skipped` and the visible review-and-try-it row, then rebuilds its runner. The guard list was agreed with t807 before merge.

Verdict: pass. No Critical or Important findings.
