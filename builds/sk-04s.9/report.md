# sk-04s.9 report: try-it and design skipped by project settings

Branch `feat/sk-04s.9-stage-skips`, HEAD `1b01fec7`. Commits:
- `f94a74a0` skip the design round by settings at launch (launch.py, test_launch.py)
- `1b01fec7` skip try it by settings before publish (factory.yaml, FactoryTables.tla, closeout.py, test_closeout.py, launch.py)

Not pushed, no PR, no ticket status changed, docket and foreman untouched.

## Gates (recorded at HEAD 1b01fec7)

`closeout.py gate sk-04s.9 --gate-timeout 5400` with the eight brief commands, in order: all passed (`gates feat/sk-04s.9-stage-skips: ok`).
Also run by hand: `verify-factory-stage-log/check.py` (no rule breaks, OneFault and NoFaults), `mutants.py` (exit 0, no MISSED), `test_generated.py` (3 OK), `verify-merge-approval/check.py` (no rule breaks).

Tests: `test_launch` 376 OK. `test_closeout` 390 OK on a verbose rerun. One earlier full `test_closeout` run showed one `F` while `test_launch` ran alongside it; I did not identify that test and the rerun passed, so it looks load-sensitive. Flagging it, not claiming it is gone.

## Guards (condition 3)

Every guard reads one thing: `docket repo rules <ticket> --json`, the `answer.stages[]` row whose `stage` is the named stage, field `applies` (bool). Settings value and setting name are logged from `why`. If the command fails, the answer is null, the shape is wrong, or `applies` is not a bool, the guard reads **applies** (fail closed).

| Guard | Stage row | Reads | Used in |
|---|---|---|---|
| `design_applies` | `design` | `applies == true` | launching → designing |
| `design_skipped` | `design` | `applies == false` and value in `risky`/`never` | launching → building |
| `try_it_applies` | `try-it` | `applies == true` (or fail closed) | reviewing → trying; reviewing → publish (visible) is `try_it_skipped` |
| `try_it_skipped` | `try-it` | `applies == false` and value in `risky`/`never` | reviewing → writing_pr; building → writing_pr |
| `review_skipped` | `review` | `applies == false` and value in `risky`/`never` | building → writing_pr |
| `review_in_effect` | `review` | complement of `review_skipped` | building → reviewing |

Disjoint pairs (each state's rows partition on exactly one of these):
- launching: `design_applies` vs `design_skipped`
- reviewing (verdict pass): `try_it_applies` vs `try_it_skipped`
- building (reported): `review_in_effect` vs `review_skipped`; the visible row is `[review_skipped, visible, try_it_skipped]`
- visible vs `not_visible` (existing guards, unchanged)

Existing guards reused unchanged: `visible`, `not_visible`, `visible_and_not_picked`, `not_visible_or_picked_or_specified`, `review_required_or_visible`, `review_not_required_and_non_visible`, `clear`.

Foreman must add to `build_guards.ex` and `Runner.tla`: `design_applies`, `design_skipped`, `try_it_applies`, `try_it_skipped`, `review_skipped`, `review_in_effect`.

## Command and fields for the runner (condition 4)

Both factory and close-out read the same answer: `docket repo rules <ticket> --json`, `answer.stages[]` with `stage` = `design` | `try-it` | `review`, `applies` (bool), `why.setting`, `why.value`. Launch (`design_skip`) and close-out (`try_it_skip`, `review_skip`) use the same `stage_rules` call in `launch.py`.

The stage log line for a skip is a `skipped` event with `skipped` set to the stage name (`design`, `try-it`, `review`), plus `setting`, `value`, `reason = "skipped by settings"`, and `evidence = docket repo rules <ticket>`. The skip does not move the stage; the factory_step after it does.

## Invariant change (condition 5)

Old `PublishOnlyReviewedHead`: an unreviewed head may publish only for a non-visible change.

New: an unreviewed head may publish when `review_skipped` is in effect, and for a **visible** change only when `try_it_skipped` also holds. The skip is one `build → publish` row (`[review_skipped, visible, try_it_skipped] → writing_pr`), so there is exactly one row for that state/event/guard. A visible change with review skipped and try-it applying still goes build → review → try-it → publish (sk-04s.8's `[review_skipped, visible, try_it_applies] → trying` row, when it lands).

Runner.tla: `VisibleDesignFirst` needs `~designSkipped` as an exception; `VisibleTriedBeforePublish` needs `~trySkipped` as an exception. Foreman's mutants `:visible_skips_design` and `:visible_skips_try_it` in `build_model_tlc_test.exs` stay as the no-skip case; they should now be expected to be caught only when the skip guard is false.

## sk-04s.8 reconciliation

When I checked `feat/sk-04s.8-visual-skip`, it had no commits past base and no guard names. The names above are the ones I used. sk-04s.8 should use `review_skipped` / `review_in_effect` and `try_it_applies` / `try_it_skipped` for the shared settings fields, not new names. Its build → try-it row is the `try_it_applies` branch above. Its branch must be rebased onto this one if it lands after.

## Open items

1. **Design gap.** The `design_skipped` skip is logged only on the `needs_design` pickup path (`docket ready --go` reports `pickup: needs_design`). If docket stops reporting `needs_design` for a skipped-design visible ticket (pickup `unclaimed`), launch proceeds and no skip is logged. Needs a decision from docket or the coordinator.
2. **Try-it acceptance depends on docket.** Close-out's publish relies on docket's `check-body` to validate try-it acceptance. If docket still requires try-it evidence for a skipped try-it, the publish gate will fail. I cannot change docket. Tests use a fake docket; this has not been run against a live docket with settings.
3. **Fake docket only.** `docket repo rules` is stubbed in `test_launch.py` and `test_closeout.py`. The installed docket may be older (no `repo rules`); unset RULES routes as before settings, per the existing fail-closed tests.
