# sk-xr6.96 report, round 2: resume is not refused by an open hold

Status: complete. Gates pass at HEAD `b2867a25e9057e21c442678e302c7c7441227776` on `fix/sk-xr6.96-open-hold-guard`.

## Round-2 finding

Spec, important: `launch.py resume` must not be refused. It logs its own recovery when it reopens the session, and it is the documented way back after `launch.py hold-limit`. The guard would have refused that path, and the coordinator would have had to hand-log a recovery that resume already writes.

## What changed

- Commit `b2867a2` (fix(sk-xr6.96): resume is not refused by an open hold):
  - `launch.py` `main()`: removed `refuse_open_hold` from the `resume` branch. `refuse_open_hold` now guards `round` only, and its docstring says `resume` and `restart` log their own recovery.
  - `test_launch.py`: replaced `test_resume_refuses_an_open_hold_and_opens_nothing` and `test_resume_goes_ahead_once_the_recovery_is_logged` with `test_resume_after_a_limit_hold_opens_the_session_and_closes_the_hold`. It runs `hold-limit` (logs a usage-limit `hold`), then `reset-limit` (the limit clears), then `resume`. It asserts the session opens, the hold is closed (`loop_record.open_hold` returns `None`), and the last event is the resume's `recovery`. I dropped the old goes-ahead test because the new one covers the same ground.
  - `skills/dispatch/go-queue.md`: the sentence now says `round` and `publish` refuse, and `restart` and `resume` are not refused because each logs its own recovery, including after `hold-limit`.
- `skills/dispatch/closeout.md` needed no change: its sentence names only `publish`.

The earlier first-round test `test_resume_refuses...` was red before this change and is gone. The new test was red first: `resume` refused the `hold-limit` hold with the printed command. After removing the guard it passed.

## Evidence

Focused runs (17 tests, all OK): the new limit-hold resume test, the existing resume tests (`test_resume_pi_build_from_finished_screen`, `test_resume_logs_recovery_without_changing_stage`), the round tests (legacy hold refuses, go-ahead after recovery), restart (not refused), `OpenHoldTest`, and the three publish tests.

Final gate (`closeout.py gate`, terminal `t7tm`, exit 0, `--gate-timeout 5400`, `TMPDIR=/var/tmp`). `builds/sk-xr6.96/gates.json` records every gate `exit: 0` at tip `b2867a25e9057e21c442678e302c7c7441227776`:

```
(cd "~/dev/utils/skills" && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.96 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts')
```

Gate timestamps: check.py 06:30:04, stage-log check 06:30:05, mutants 06:30:47, merge-approval 06:57:56, both `nice` run_tests 07:06, both uv runs 07:13. The whole run took about 43 minutes on a loaded machine.

## Review notes

- **Standards:** nothing new. The removed call leaves the helper's behaviour unchanged for `round`.
- **Spec:** all round-2 items are done, and the publish, round and restart tests from round 1 still pass. The brief's Done-when list holds: publish and round refuse and name the row and command; each goes ahead after a recovery; restart is unaffected; the legacy row counts. Resume now opens and closes a limit hold itself.
- **Risk:** removing a guard only restores the pre-change behaviour for `resume`. No format or lock changes.
- **Open, carried from round 1 (not changed):**
  1. Holds on ended builds stay open after `end`, so a later build on the same ticket is refused until someone logs a recovery into the old history. Scoping to the current build would fix it, but it changes the decided rule.
  2. `launch.py start` and `go`/`prepare` remain unguarded (not in the brief).
  3. The model has no hold state, so the new guard is not in `FactoryStageLog.tla`. The check and mutants pass.

## Remaining work

None for the brief's scope, pending your decision on open item 1.

## Commits

- `2d4ed3d` feat(sk-xr6.96): open-hold reader for the stage log
- `c0abb20` feat(sk-xr6.96): publish refuses an open stage-log hold
- `060b642` feat(sk-xr6.96): round and resume refuse an open stage-log hold (resume reverted in round 2)
- `6a101f8` docs(sk-xr6.96): name the open-hold refusal in closeout and go-queue
- `b2867a2` fix(sk-xr6.96): resume is not refused by an open hold

## Try it

None: no user-facing change.

## Terminals

- `t7tm` (`sk-xr6.96-gate-r2`): this round's gate terminal. It exited 0 and is still listed.
- `t7tk` (`sk-xr6.96-gate`): round 1's gate terminal, also exited 0 and still listed. The coordinator removes both (`hc rm t7tk`, `hc rm t7tm`). I started no test sessions.
