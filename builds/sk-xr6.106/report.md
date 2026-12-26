# sk-xr6.106 report

## What changed (commit 1de9f34d)
- `factory/factory.yaml`: two rows from `awaiting_approve` on a new world event `approval_gates_stale` (`closeout.py approved` refused with "missing gates" or "gates ran against another base"):
  - 27a, guard `approve_names_current_head` + `regate_passes` → `merging`, effects `approved`, `run_guarded_merge`.
  - 27b, guard `approve_names_current_head` + `regate_fails` → `reviewing`, effects `log_review`, `start_reviewer` (fix round, as row 30).
  - The runner maps the guard to `closeout.py regate <ticket>` (run once per event) and the effect `approved` to `closeout.py approved <ticket>`. The head never changes, so Approve still covers it.
- `docs/specs/factory-runner.md`: rows 27a/27b added.
- `verify-factory-stage-log/check.py`: `regate_findings` reads `x-runner.rows` and requires both rows. TLC cannot see them, because row 27 already gives the `merge-approval → integrate` stage edge.
- `mutants.py`: `ROW_MUTANTS` drops both rows, drops the fail row, and removes the regate guard (straight to merging). All caught, 0 MISSED. `SKILL.md` notes the check.

## Evidence
Final gate (`closeout.py gate sk-xr6.106 --gate-timeout 5400`, terminal t82w), passing at HEAD 1de9f34d, with these `--gate` commands in order:
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Output: `gates feat/sk-xr6.106-regate-row: ok`. A first attempt (t82v) failed only because I omitted `--gate`.

## Review notes
- Standards: follows the 29/30 pattern (shared regate result, guard names). `check_factory` accepts the rows, and every blueprint edge is still covered.
- Spec: the table now answers the 2026-12-25 refusal (sk-cmw, sk-gmv.5) with regate then approved, not a missing rule. I did not replay it against a live runner.
- Risk: **changing `factory.yaml` pauses foreman's runner until its pin is updated.** Foreman must also implement the `approval_gates_stale` event, detected from the `approved` refusal text. It also needs the regate guard and the effect mapping. Nothing was changed in `closeout.py` or foreman.
- Open: the regate-guard wording on a world-sourced row has no `clear` guard (world rows don't need one).

Terminals started: t82v (exited), t82w (exited). No test sessions.
