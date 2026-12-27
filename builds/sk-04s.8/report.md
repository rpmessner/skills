# sk-04s.8 report: visible changes can skip review by settings

Branch `feat/sk-04s.8-visual-skip`, passing HEAD `18160f46`, base `06ffe736`. Three commits:

- `b89a89d8` factory graph: build → try-it for a visible review skip; runner guard; verifier model and mutants.
- `86de9d7b` launch: `FACTORY_STEPS` rows for `publish visible` with `skip review`; `stage_rules` fail-closed tests.
- `18160f46` closeout: visible changes skip review only by docket's settings; their try-it still runs.

## What changes

- Visible change, docket says review does not apply (setting `never` or `risky`): build goes to **try-it**, then publish. The skip is logged as `skipped` with `skipped=review`, `setting`, `value`, reason `skipped by settings`, evidence `docket repo rules <ticket>`. The try-it trial and its recording still run.
- Switch off, or docket says review applies: visible changes still need review. Non-visible behaviour is unchanged.
- Docket unavailable (missing command, nonzero exit, unreadable output, null answer, unknown row shape, or no `review` row): review applies.

## Foreman items (a)–(d). Nothing in foreman was edited.

**(a) Guards.** In `factory/factory.yaml` `x-runner`, all three are on `building` + `reported` and are disjoint:
- `review_required` (renamed from `review_required_or_visible`) → reviewing. Reads: `review` row `applies` is true.
- `review_not_required_and_non_visible` → existing row. Reads: `applies` false and change not visible.
- `visual_review_skipped` → trying (new). Reads: `applies` false and change visible.

Fields: docket `answer.stages[]` where `stage == "review"`: `applies` (bool), `why.setting`, `why.value`. Visibility comes from the ticket's visual classification (approved design picks, `a.marked` in closeout.py).

**(b) Fail closed.** `launch.stage_rules` returns None on any doubt and closeout then requires review. Tests: `test_factory_step.StageRulesFailClosedTest` (6 cases: missing command, nonzero exit, non-JSON output, null answer, bad row shape, review applies → review required); `test_closeout` `test_visible_change_fails_closed_when_docket_cannot_answer`.

**(c) Command and field.** `docket repo rules <ticket> --json`, read `answer.stages[stage=review].applies`; skip only when it is false and `why.value` is `never` or `risky`. The `skipped` loop.md line carries the stage it was logged at (`build`, or `try-it` for a retry). The installed docket 0.1.0 may not have `repo rules`; then review applies, which is the safe direction.

**(d) Invariant.** `PublishOnlyReviewedHead` currently allows an unreviewed head only for non-visible changes. After this change it also allows an unreviewed visible head when the stage log has a `skipped` review event carrying setting and value from docket, and a `try-it` stage logged before publish. Foreman needs that change; I did not make it.

## Not done

- The combined review + try-it skip (sk-04s.9) is not added.
- `closeout.md` has no line about the visible skip. Optional; not added.

## Walkthrough recording

Enforced today, and still enforced. The Try it rule in `skills/dispatch/closeout.md` requires `walkthrough record` for user-facing work, and the try-it stage in `factory.yaml` sits before publish on the visible path. That is a procedural rule: no code checks the recording file.

## Evidence

- `check.py` (repo): exit 0.
- `verify-factory-stage-log/check.py`: NoFaults 918 states, OneFault 3456 states, no rule breaks.
- `verify-factory-stage-log/mutants.py`: exit 0, none missed. Added mutants: drop edge build → try-it; drop FACTORY_STEPS row `('publish visible', 'build', 'skip review')`.
- `verify-factory-stage-log/test_generated.py`: 3 tests OK.
- `verify-merge-approval/check.py`: exit 0.
- `test_factory_step` (28 tests, including 4 `VisibleSkipStepsTest` and 6 `StageRulesFailClosedTest`): OK.
- `test_closeout` visible tests (earlier targeted run, 35 tests incl. visible/review/skip): OK. Three visible tests replaced the old "settings skip it → refused" test. Tests cover: skip by settings runs try-it; review applies keeps review; docket unavailable keeps review.
- Full dispatch suite before the last commits: 1328 tests, 59 failures in `test_go_state` (32 on the base commit too) and one in `test_closeout` part 2/4. Each failing module passes when rerun alone, on both the worktree and an untouched export of `06ffe736`: `test_go_state` 90 OK on both, and the failing `test_closeout` test passes alone on both. The failures look like load or timing, not this change. Please check whether `run_tests.py` needs a rerun policy.
- Gates recorded at `18160f46`: `closeout.py gate sk-04s.8 --gate-timeout 5400` with all 8 commands from the brief. Result `gates feat/sk-04s.8-visual-skip: ok`.

## Code review (Standards, Spec, Risk), in session

- Standards: `visual_review_skip` and `review_skip` each have one job. Fail-closed reads; no new abstraction.
- Spec: visible skip only by settings, try-it always before publish, switch off keeps review. Matches the brief and the four points above.
- Risk: a visible change with `applies` false needs both the setting and the value. Under docket 0.1.0 without `repo rules`, visible changes keep review. Nothing Critical or Important left open.
