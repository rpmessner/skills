# sk-0kq.19 — keep the build model on tip-merge conflicts

Commit: `809cfab015632225d5cc973fdc7e7fa28846d39c` on `fix/sk-0kq.19-conflict-round`. Reviewed against `0f939785d4583ce6ca92acf72df10ea3f36613d6`. Worktree clean after gates.

## What changed

- `closeout.py` marks a real Git conflict from unmerged index entries and sends it with `round --merge-conflict`. A failed gate after a clean merge still uses the ordinary round path.
- `launch.py` skips automatic model selection for that conflict round, including at the stuck-review threshold. The round still increments `Fix rounds` and asks for `fix_round` rather than `step_up`. Ordinary review rules and stage logging are unchanged.
- `models.md` documents the exception. The explicit conflict flag is the smallest option that preserves ordinary behavior without parsing error text: passing `--model <recorded model>` would invoke explicit-model validation and newly refuse a recorded model with a usage-limit mark.

## Evidence

- RED: from `skills/dispatch/scripts`, `python3 -m unittest test_closeout.CloseoutTest.test_tip_merge_conflict_keeps_sol_on_the_second_fix_round` reproduced an actual trial Git conflict and failed with `docket refused the step_up slot ask`.
- GREEN: six focused CLI tests passed. The same Git conflict asked for `fix_round`, relaunched on Sol, incremented the count to two, wrote no model-switch entry and pushed nothing. A failed gate after a clean merge asked for `step_up` and recorded Astra. A waiting conflict grant still sent nothing. A live conflict past the stuck threshold kept its model; ordinary second-round review still required `step_up`, and ordinary stuck review still switched to Fable.
- `docket check` in the main checkout returned `valid: true`, no errors, and unrelated ticket warnings.

## Review notes

- **Standards — Ready.** No findings. The exception type follows the existing trial-merge failure boundary; the launch change only gates model selection, without adding a lifecycle transition or changing a `factory_step` call.
- **Spec — Ready.** No findings. Conflict and gate-failure CLI tests exercise the same starting model and fix-round count with different outcomes. Existing review and stuck-review tests pass unchanged.
- **Risk — Ready.** No findings. The new flag is scoped to rounds started with findings; it cannot be combined with `--model`. The existing slot and stage paths are used unchanged. Safety fact, proof level 4: a real Git conflict in the fake closeout environment requests `fix_round`, and a clean merge with a failing gate still requests `step_up`.

No remaining build work. Live provider/Herdr switching was not exercised; integration tests use the existing fakes. No browser check or preview applies. No fresh agent sessions started; final gate terminal `t8yg` exited.

## Final gate

From `~/dev/utils/skills`, ran `TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.19 --gate-timeout 5400` with one `--gate` per command, in this order:

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Terminal `t8yg` exited 0:

```text
check_gate sk-0kq.19: ok
gates fix/sk-0kq.19-conflict-round: ok
```

Receipt `~/dev/utils/skills/builds/sk-0kq.19/gates.json` records eight zero exits at `809cfab015632225d5cc973fdc7e7fa28846d39c`.
