# sk-xr6.98 report

## Status
Complete. Commit `a146fb28` on `fix/sk-xr6.98-resume-grant` passes all eight gates in `builds/sk-xr6.98/gates.json` (tip `a146fb28bdd8ef14f0db4c8c1b1e0e486746312c`, base `ff0b51707883c408ac4204fee6842ea3036394e7`).

## What changed
- Commit `a146fb28` (3 files, +22 / -11):
  - `skills/dispatch/scripts/launch.py`: `inherited_step_up` renamed to `inherited_finishing_grant`. A fix round that does not step up now redeems a live `step_up` or `resume` grant for the same ticket. The message prints the grant's actual job: `redeeming the <job> grant for this fix round; it does not step up`. `require_grant` is called with the grant's own job.
  - `skills/dispatch/scripts/test_launch.py`:
    - new `test_resume_grant_covers_a_fix_round` (red before the change, green after);
    - `test_round_cannot_use_another_jobs_grant` now uses an `after_pick` grant instead of `resume`, because its old resume assertion encoded the behaviour this ticket reverses. Its refusal assertion is kept.
  - `skills/dispatch/models.md`: one sentence now names `step_up` or `resume`.

## Evidence
- Red: `test_resume_grant_covers_a_fix_round` failed with `slot granted to resume, not fix_round`.
- Green: 8 focused round and grant tests passed before the gates (`test_resume_grant_covers_a_fix_round`, `test_round_cannot_use_another_jobs_grant`, `test_stale_step_up_grant_covers_a_fix_round_that_does_not_step_up`, `test_step_up_requires_step_up_grant`, `test_granted_rerun_uses_grant_without_asking`, `test_round_waiting_for_slot_sends_nothing`, `test_round_refused_ask_stops_with_docket_message`, `test_no_slot_verb_round_unchanged`).
- Gates (closeout gate, terminal `t7xf`, all exit 0 at `a146fb28`), in order:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

## Review notes (code-review, Standards then Spec, Risk)
- Standards: no added line over 120 columns. Nit, open: `require_grant(ticket, grant['job'], grant)` now checks only expiry, not the job. Correct, but the call reads as if it checks the job.
- Spec: resume to fix round redeems; step_up still works; other pairs refuse. No scope creep.
- Risk: redemption records the grant's own job, as the step_up path already does. The permit-identity job check is unreachable for fix rounds, because `prepare_build` pre-redeems only `new`, `design_round` and `after_pick`.

## Remaining work
None for this ticket.

## Commit SHA
- `a146fb28`
