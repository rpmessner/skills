# sk-04s.8 round 2: guard names match sk-04s.9

Branch `feat/sk-04s.8-visual-skip`, passing HEAD `ef4e0153` (round 1 was `18160f46`). Base `06ffe736`.

## What changed

- `factory/factory.yaml`
  - building → reviewing (`reported`): guard is now `[review_in_effect, review_required_or_visible]`. `review_required_or_visible` keeps its name and meaning from `06ffe736`. Round 1 had renamed it to `review_required`; that is reverted.
  - building → trying (`reported`): guard is now `[review_skipped, visible, try_it_applies]`, replacing `visual_review_skipped`. Effects unchanged (`log_try_it`, `start_presenter`).
  - x-runner header comment defines the guards (see below).
  - Not added: sk-04s.9's `[review_skipped, visible, try_it_skipped] → writing_pr` row.
- `skills/dispatch/scripts/test_factory_step.py`: `ReviewTryItGuardRowsTest` (2 tests) parses factory.yaml with the repo's own parser and pins both building rows' guard lists.
- Unchanged: `launch.py` FACTORY_STEPS, `closeout.py`, `loop_record.py`, `FactoryStageLog.tla`, `FactoryTables.tla`, `mutants.py`. The stage edges did not change, and the verifier models edges, not guard names. The existing mutant `drop_edge('build', 'try-it')` still covers the new edge.

## Guard definitions

All four read docket's answer from `docket repo rules <ticket> --json` (`answer.stages[]`: `stage`, `applies`, `why.setting`, `why.value`). The same field and fail-closed rule as sk-04s.9's closeout code.

- `review_skipped`: stage `review` has `applies` false and `why.value` is `never` or `risky`.
- `review_in_effect`: not `review_skipped`.
- `try_it_skipped`: stage `try-it` has `applies` false and `why.value` is `never` or `risky`.
- `try_it_applies`: not `try_it_skipped`.
- Docket cannot answer (missing command, error, null answer, bad row shape): `review_in_effect` and `try_it_applies` are true. Review runs and try it runs.

## Foreman guard list

Foreman codes these names (build_guards.ex, Runner.tla):

- `review_in_effect`
- `review_skipped`
- `review_required_or_visible` (existing, unchanged)
- `try_it_applies`
- `visible` (existing)

Building transitions on `reported` in this branch:
1. `[review_in_effect, review_required_or_visible]` → reviewing
2. `review_not_required_and_non_visible` → writing_pr (existing)
3. `[review_skipped, visible, try_it_applies]` → trying

Foreman must also code the sk-04s.9 try-it-skipped row when that branch merges. This branch does not add it.

PublishOnlyReviewedHead: publish is still reached from reviewed heads, except that a visible publish with a logged review skip skips review. This is the existing `publish_skips_review` path, unchanged from round 1.

## Evidence

- `check.py` (verify-factory-stage-log): NoFaults 918 states, OneFault 3456 states, no rule breaks.
- `mutants.py`: every mutant caught, exit 0.
- `test_factory_step`: 30 tests OK, including the two new ones.
- Gates at `ef4e0153`, recorded with `closeout.py gate sk-04s.8 --gate-timeout 5400`: `check_gate sk-04s.8: ok`, `gates feat/sk-04s.8-visual-skip: ok`.

Gate commands, in order:
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Run from `~/dev/utils/skills` through terminal `t88h` (label `ticket=sk-04s.8`, `scratch=1`).

## Review (Standards, Spec, Risk), in-session

- Standards: no findings. Guard definitions are in one place (the x-runner header).
- Spec: coordinator's Important finding (guard names conflict with sk-04s.9) fixed in `ef4e0153`. The Minor closeout.md line is left out, as the review says.
- Risk, open: closeout does not evaluate `try_it_applies`. A visible change whose try-it docket skips still runs its trial on this branch. This is the safe direction. sk-04s.9's `publish_skips_try_it` and its row own that skip. Not fixed here, by design.
- Risk, resolved by the coordinator: the round-1 `test_go_state` and `test_closeout` failures came from a full `/tmp`, fixed by PR 400. No rerun policy.

## Walkthrough recording

Still enforced procedurally, not by code. `skills/dispatch/closeout.md` (Try it rule, `walkthrough record`) and the try-it stage prompt in factory.yaml require it. Nothing checks the recording file. Unchanged from round 1.

## Try it

No preview or walkthrough. This change touches factory.yaml, launch and closeout only, with no user-facing UI. No browser checks.

## Remaining work

None on this branch. The sk-04s.9 try-it-skipped row and code belong to sk-04s.9. Foreman changes (build → try-it edge and x-runner rows) are described above for t807; foreman was not edited.
