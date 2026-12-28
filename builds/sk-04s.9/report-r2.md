# sk-04s.9 round 2: report

Branch `feat/sk-04s.9-stage-skips`, worktree `skills-worktrees/sk-04s.9-stage-skips`. Round-1 base `06ffe736`. Commits this round:

- `4e6f0ecc` feat(sk-04s.9): log the design skip whatever the pickup
- `b75daec1` fix(sk-04s.9): publish keeps the existing building row without log_publish

## Review items

1. **Design skip logged whatever the pickup. Closed.** `launch.py start` now skips design when docket's answer says `design never` and the ticket is visible, even if `docket ready --go` reports `unclaimed`. Visibility comes from `docket show <ticket> --json` field `visual` (visible = not `'no'`). The skip is logged before `prepare → build`. Test: `test_design_never_logs_the_skip_when_docket_reports_unclaimed` (skip logged, no Design line needed). `test_design_that_applies_keeps_today_refusal_when_docket_reports_unclaimed` (design applies → today's refusal).
   Known gap: `unpicked_visible` and the skip cover only the launch's ticket. Other tickets of a multi-ticket build are not checked. An approved pick with a Design line counts as picked.
2. **`log_publish` reverted on `building → writing_pr [review_not_required_and_non_visible]`. Closed.** Both building rows now have effects `start_pr_writer` only. The visible row (`review_skipped, visible, try_it_skipped`) logs `skipped` events in `closeout.py`, not via the row.

## Item 2 from the coordinator: try-it skip vs `check-body`. Closed

docket's `pull check-body` checks only design parts of a PR body and never `## Try it`, so a settings-skipped try-it does not fail publish. The gate relies on `docket repo rules <ticket> --json` instead:

- Command: `docket repo rules <ticket> [--pull URL] --json`
- Field: `answer.stages[]`, row with `stage: "try-it"`, `applies` (bool), `why: {setting, value, risks}`.
- A skip is taken only when `applies` is false AND `value` is in `SKIP_VALUES` (`risky`, `never`).
- A non-visual ticket gives `applies=false`, `value="visual only"`. `visual only` is not in `SKIP_VALUES`, so it is never a settings skip. Test `test_visual_only_try_it_answer_is_not_a_settings_skip_for_a_visible_change`: publish goes review → try-it → publish with no skipped event.

## Fail closed

Command failure, unknown version, null answer or malformed shape gives `applies` (never `skipped`). Tests: `test_visible_change_with_malformed_try_it_answer_keeps_review_and_try_it`, and the unreadable-design test.

## Guards (for foreman's `build_guards.ex` and `Runner.tla`)

Rows in `factory/factory.yaml` (`x-runner.rows`) name these guards. Each one is a predicate foreman evaluates against the payload named here.

| Guard | Used by | Payload field it reads |
|---|---|---|
| `visible` | launching → designing/building, reviewing → trying / writing_pr, building → writing_pr | docket `show --json` `visual`: visible = not `'no'` |
| `visible_and_not_picked` | launching → designing, launching → building | visible AND no approved pick and no Design line |
| `not_visible_or_picked_or_specified` | launching → building | not visible, or picked, or visual specified |
| `design_applies` | launching → designing | `docket repo rules` `stages[design].applies` = true |
| `design_skipped` | launching → building | `docket repo rules` `stages[design]`: applies false and value `never` or `risky`; logged as `skipped` event `skipped=design` |
| `review_in_effect` | building → reviewing | a review is started for this head (stage log) |
| `review_required_or_visible` | building → reviewing | review routing requires review, or the change is visible |
| `review_not_required_and_non_visible` | building → writing_pr | docket review routing `needs_review` false and not visible |
| `review_skipped` | building → writing_pr (visible) | `docket repo rules` `stages[review]` applies false and value `never` or `risky`; logged as `skipped` event `skipped=review` |
| `not_visible` | reviewing → writing_pr | not visible |
| `try_it_applies` | reviewing → trying | `docket repo rules` `stages[try-it].applies` = true |
| `try_it_skipped` | reviewing → writing_pr (visible); building → writing_pr (visible) | `docket repo rules` `stages[try-it]` applies false and value `never` or `risky`; logged as `skipped` event `skipped=try-it` |

`visual only` (try-it answer for a non-visual ticket) is not `never` or `risky`, so `try_it_skipped` is false for it. See the review item 2 section.

Each `skipped` loop.md line carries the stage it applies to: `skipped=<stage>` with `setting` and `value`, where `<stage>` is `design`, `review` or `try-it`.

## Reconciling with sk-04s.8 (t87d, `feat/sk-04s.8-visual-skip`)

Its planned guard `[review_skipped, visible, try_it_applies]` → trying uses the same names. Its visible build → publish row, with review and try-it both skipped, is `review_skipped` + `try_it_skipped` on a visible change. It must be committed on the same names. `PublishOnlyReviewedHead` in foreman becomes: visible builds may publish without a review head only when `try_it_skipped` AND `review_skipped` both hold, replacing today's `reviewWaived /\ ~visible`.

## Foreman changes (report only, not edited)

- `Runner.tla` `VisibleDesignFirst`: accept a settings-skipped design (`picked \/ designSkipped`).
- `Runner.tla` `VisibleTriedBeforePublish`: accept a settings-skipped try-it (`tried = head \/ tryItSkipped`).
- `Runner.tla` `PublishOnlyReviewedHead`: see the sk-04s.8 section above.
- `build_model_tlc_test.exs` mutant `visible_skips_try_it` (`reviewing → writing_pr`, unguarded) stays a mutant. It is still caught by `VisibleTriedBeforePublish` once the settings-skip branch is guarded. The settings skip must be a separate row with `try_it_skipped` guard.
- The acceptance-3 wording "visible skipping try-it" in `tickets/fm-0v5.3.md` becomes "visible skipping try-it without a settings skip".

## Verification at this tip

- `verify-factory-stage-log/check.py`: NoFaults 910 states, OneFault 3408 states, no rule breaks. `FactoryTables.tla` unchanged.
- `mutants.py`: exit 0, no MISSED.
- `test_generated.py`: OK.
- `test_closeout -k visible`: 6 OK.
- `run_tests.py -s skills/dispatch/scripts`: 1332 tests, 1 timeout error in `test_granted_rerun_uses_grant_without_asking` under load (average load ~45). Passes alone.

## Gates

Command (from `~/dev/utils/skills`):

```sh
python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.9 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

First run at `b75daec1`: gate 5 failed on a 10-second subprocess timeout in `test_agy_launch_records_harness_and_falls_back_to_pi_on_neon_limit` (load-induced; passes alone). Log: `builds/sk-04s.9/gate-fail-1.log`.

Second run at passing HEAD `b75daec1` (branch `feat/sk-04s.9-stage-skips`): `check_gate sk-04s.9: ok`, `gates feat/sk-04s.9-stage-skips: ok`, exit 0. Log: `scratchpad/gates-r2b.log`.

Guard field mappings above are read from the row names and the launch/closeout code paths. Foreman's predicate definitions were not checked against them.

## Known gaps

- Multi-ticket builds: the design and try-it skip checks cover only the launch's ticket.
- Pick approval: a Design line in the build counts as picked, not the approved record.
- One extra `docket show` per launch on the design branch.
- Test timeouts of 10 seconds are load-sensitive. Under load the suite times out; I did not raise the timeouts.
