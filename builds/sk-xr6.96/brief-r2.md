# Brief: sk-xr6.96

## This build
- Ticket: sk-xr6.96
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.96-open-hold-guard on fix/sk-xr6.96-open-hold-guard
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.96-open-hold-guard
- Base: 789bf7e513bfebad221b221d7f18f6dd7917a51c
- Report: ~/dev/utils/skills/builds/sk-xr6.96/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`closeout.py publish`, `launch.py round` and `launch.py resume` refuse while the build's stage log has a `hold` event with no later `recovery`. The refusal names the row and the `loop_record.py event <ticket> recovery --outcome resume --resume-at <stage> …` command to log first. Today they move the stage anyway, and Foreman reports a disagreement (sk-x1e, from sk-cez on 2026-12-24).


## This round
One finding from review (Spec, important):

- **`launch.py resume` must not be refused.** Like `restart`, it logs its own recovery when it reopens the session: `factory_event(args.ticket, 'recovery', outcome='resume', reason='reopened the finished build session', …)` in `main()`. It is also the documented way back after `launch.py hold-limit`, which logs a `hold` (cause `usage-limit`): the limit clears, `go-state.py` lists the ticket under `ready_to_resume`, and the coordinator releases the hold and runs `launch.py resume` (see `skills/dispatch/models.md`, "New launches, limit holds and limit resets"). With the guard, that path is always refused, and the coordinator would have to hand-log a recovery that resume already writes.
  - Remove `refuse_open_hold` from `resume`. Keep it for `round` and `closeout.py publish`.
  - Replace `test_resume_refuses_an_open_hold_and_opens_nothing` with a test that a `hold-limit` hold followed by `resume` opens the session and logs the recovery, so the hold is closed (`open_hold` returns `None` afterwards). Keep or adapt `test_resume_goes_ahead_once_the_recovery_is_logged` only if it still adds something.
  - Update the closeout.md/go-queue.md sentences and the report: publish and rounds refuse; restart and resume log their own recovery.

Everything else passed review. Rerun the focused tests, then the gates through `closeout.py gate` with `--gate-timeout 5400`, and send the report as before.

## Read first
- `docket show sk-xr6.96` and `docket show sk-x1e`, in the main checkout.
- `AGENTS.md` in the worktree.
- `builds/sk-cez/loop.md` in the main checkout, read-only: rows 46–52 are the real case. Row 47 is a legacy hold row with no `cause`; it still counts as a hold.
- `skills/dispatch/scripts/loop_record.py`: how `hold` and `recovery` events are written and parsed (typed positional form and legacy `--event`), and the stage log reader (`logged_stage`, `moved_from`).
- `factory/factory.yaml`: the `held` state and its recovery edge (`return_to`, `return_to_only`). The recovery's `resume_at` must be the held row's `return_to`. Use that to fill the printed command's `--resume-at`.
- `docs/specs/factory-runner.md` around the held state (lines ~362 and ~442).
- Places that already release or recover holds: `launch.py restart` (writes a recovery), and closeout's `settle_publish_holds`/serial-publish holds. Those are docket holds, a different thing: this ticket is about the stage-log `hold` event.


## Tickets
sk-xr6.96

## Skills
- Use `tdd` at the CLI seams: `test_closeout.py` (publish) and `test_launch.py` (round, resume).
- First red test: a stage log with a `hold` and no recovery makes `closeout.py publish` exit 2. The output names the row and the recovery command, and nothing is merged or pushed.
- Use `verify-factory-stage-log`: the change reads the stage log ahead of `factory_step` calls. Run its check and mutants.


## Decisions already made
- Refuse rather than log a recovery automatically. Only the coordinator knows why a hold cleared, and the recovery needs a reason and evidence.
- A hold is open when the last `hold` event in the stage log has no `recovery` event after it. A stage move after the hold does not close it.
- `launch.py restart` already writes its own recovery, so it isn't refused.
- An unreadable stage log: keep each script's current behaviour on read failure. Don't add a new way to fail.


## Scope and boundaries
- **Allowed:** `loop_record.py` (a small open-hold helper), `closeout.py` publish, `launch.py` round/resume, their tests, and a line in `closeout.md`/`go-queue.md` naming the refusal.
- **Off limits:** `factory/factory.yaml`, foreman, docket, past `loop.md` records.
- **Sibling work:** no other build is running. Published, awaiting approval, and touching `launch.py` or `closeout.py`: sk-cez, sk-xr6.95, sk-xr6.93, sk-mlw, sk-xr6.91 and sk-xr6.94. Keep the change small and local so merges stay easy.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp`, one full suite at a time, focused tests with `nice -n 19`. Use `--gate-timeout 5400`.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Tests:
  - publish, round and resume refuse on an open hold, naming the row and the recovery command;
  - each goes ahead after a recovery is logged;
  - restart is unaffected;
  - a legacy hold row also counts.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd "~/dev/utils/skills" && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.96 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.96-open-hold-guard. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
