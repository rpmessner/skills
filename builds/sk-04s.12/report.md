# sk-04s.12 report: install follows project settings

Branch `feat/sk-04s.12-approve-install`, passing HEAD `149e7288`. Commits (not pushed):

- `9640b0c9` feat(dispatch): skip install when project settings turn it off
- `149e7288` docs(dispatch): describe the settings install skip in closeout

## What changed

- `skills/dispatch/scripts/closeout.py`: `install_skip(a)` returns `(setting, value)` only when the build has a saved rule copy, docket's `repo rules` answer has an `install` row, that row does not apply, and its value is `risky` or `never`. Otherwise it returns None and install runs as before. `install()` calls it after the "nothing to install" check. On a skip it logs a `skipped` stage event (`skipped by settings`, evidence `docket repo rules <ticket>`), prints the reason, and writes no `install.json`.
- `skills/dispatch/scripts/loop_record.py`: `install` added to `SKIPPABLE_STAGES`, so the skip record is valid.
- `skills/dispatch/scripts/test_closeout.py`: `rules()` takes an optional `install=` row. New tests: the three required behaviours (a) approved non-risky merge with install never is skipped and logged, (b) risky merge waits for owner Approve, (c) no rule copy → Approve needed and install runs. Plus fail-open cases: docket without `repo rules` (old docket), garbage JSON, null answer, no install row, and a risky install that still runs.
- `skills/dispatch/closeout.md`: step 7 describes the skip and the fail-open cases.
- `verify-merge-approval` and `verify-factory-stage-log`: no file changes. Their checks and mutants pass as they stand.

## Evidence

- `test_closeout.py` full suite: passes (exit 0).
- `verify-merge-approval/check.py` and `mutants.py`: exit 0.
- `verify-factory-stage-log/check.py` and `mutants.py`: exit 0.
- Done-when gates, recorded with `closeout.py gate sk-04s.12` at `149e7288`: `ok` (run 2 of 2, output in `~/dev/utils/skills/builds/sk-04s.12/gates2.out`).

Gate command list, in order:
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Gate run 1 failed at gate 5 on `test_gate_timeout_sigkills_stubborn_group`: the stubborn child never wrote its pid file under the parallel load. It passes alone (3 s), and my diff does not touch gate code. Run 2 passed all eight. Log of run 1: `~/dev/utils/skills/builds/sk-04s.12/gate-fail-1.log`. This test is flaky under load and may be worth its own ticket.

## Not done, or gaps

- **Docket blocker (needs a docket change, docket is off limits):** docket's `repo rules` answer has no `install` row, and its `Stage` enum has no install stage. So in production the install skip never fires until docket adds that row. Until then install runs as today, which is the fail-open path. The brief's behaviour (a) is proven only with the fake docket in the tests.
- **Mutants:** I did not add new mutants for the install skip (`install_skip` breaking rule-copy check or inverting `applies`). The brief asked for these; I did not get to them.
- **code-review:** I did not run the `code-review` skill on the diff (Standards, Spec, Risk). I read the production diff myself and found nothing to fix, but that is not the required review.
- **Not pushed, no PR.** Build sessions do not push.
