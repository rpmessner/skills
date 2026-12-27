# sk-04s.12 report, round 2: writer close-out reports install skipped by settings

Branch `feat/sk-04s.12-approve-install`. Passing HEAD `f23c2528`. Not pushed.

Commits this round:
- `f23c2528` docs(factory): writer close-out reports install skipped by settings

Round 1 commits, unchanged: `9640b0c9` (install skip, tests, stage-log allowance), `149e7288` (closeout.md).

## What changed

- `factory/workers/writer/worker.md`: one paragraph added after the pictured-question paragraph. When the stage log has a `skipped` event naming `install`, close-out evidence says the install was skipped by settings, with the event's `setting` and `value`, and expects no `install.json`. When install ran, it reports `install.json`'s result as before.
- No code change.

## Evidence

- All eight done-when gates, recorded with `closeout.py gate sk-04s.12` at `f23c2528`: `ok`. Output: `~/dev/utils/skills/builds/sk-04s.12/gates-r2b.out`.

Gate command list, in order:
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Two earlier attempts at `f23c2528` failed (`gates-r2.out`, `gate-fail-2.log`). Both failures were 10-second subprocess timeouts in `test_closeout` (`launch.py prepare` and similar), across unrelated publish, design-image and retire tests. The machine was overloaded at the time (load average 33–55 on 16 cores), with other sessions running `sk-xr6.116`, `sk-04s.11` and docket test jobs. The gate rerun with the same HEAD passed. I did not change any test or timeout to get this result.

## Review

- Round 1 review (`builds/sk-04s.12/review.md`): pass, no Critical or Important findings.
- This round's change is documentation only. Checked: the instruction names the event fields the stage log writes (`skipped`, `skipped=install`, `setting`, `value`), matching `install_skip` in `closeout.py`.

## Open items

- Round 1 gaps still apply, and nothing this round changes them:
  - Docket's `repo rules` answer has no `install` row, so the skip cannot fire in production until docket adds one. Docket is off limits for this build.
  - No mutants were added for `install_skip`.
  - The foreman watcher must accept a `skipped` event naming `install`. The review notes say the coordinator tells t807.
- `test_gate_timeout_sigkills_stubborn_group` and the publish and retire timeouts are load-sensitive. They pass alone and in a quiet run. They may warrant their own ticket.
