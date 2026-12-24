# sk-xr6.96 report: publish, round and resume refuse an open stage-log hold

Status: complete. Gates pass at HEAD `6a101f8c0f05d0c9031ebedc1b02cca6291ce38c` (on `fix/sk-xr6.96-open-hold-guard`, base `789bf7e`).

## What changed

An open hold is the last `hold` event in the build's stage log with no `recovery` event after it. Stage moves and `hold-recovery` receipts do not close it. A legacy hold row without `cause` counts as a hold.

- `loop_record.py`: `open_hold(text)` returns `(row, entry)` for the open hold (one-based stage-log row, as `hold_index` counts). `hold_refusal(ticket)` reads the loop with `docket doc path loop` and returns the refusal text, or `None`. The text names the row, the held stage and the command to log first: `python3 "$D/loop_record.py" event <ticket> recovery --outcome resume --resume-at <held stage> --reason '<why the hold cleared>' --evidence '<evidence>'`. `--resume-at` is the stage the hold recorded, which is the held row's `return_to`. A read failure returns `None`, as before.
- `closeout.py publish`: in `main()`, before any lock or effect, prints the refusal to stderr and returns 2. Nothing is merged or pushed.
- `launch.py round` and `launch.py resume`: `refuse_open_hold(ticket)` raises before any lock or write, so the refusal is `launch: refused: ...` with exit 2.
- `launch.py restart`: unchanged. It writes its own recovery.
- Docs: one sentence in `skills/dispatch/closeout.md` step 6 and one in `skills/dispatch/go-queue.md` Hold.

Commits:
- `2d4ed3d` feat(sk-xr6.96): open-hold reader for the stage log
- `c0abb20` feat(sk-xr6.96): publish refuses an open stage-log hold
- `060b642` feat(sk-xr6.96): round and resume refuse an open stage-log hold
- `6a101f8` docs(sk-xr6.96): name the open-hold refusal in closeout and go-queue

## Tests (red first, then green)

Red was confirmed before each implementation step: the three publish tests failed with publish running straight through the open hold, and the four round/resume refusal tests failed the same way. `restart` passed before and after.

- `test_loop_record.OpenHoldTest` (8): no hold; hold open at its row; recovery closes; stage move after the hold does not close; last hold decides after an earlier recovery; legacy row counts; `hold-recovery` receipt does not close; a non-event line does not count.
- `test_closeout.FactoryStageTest`:
  - `test_publish_refuses_an_open_hold_and_names_the_recovery`: exit 2, names the row and `event x-1 recovery --outcome resume --resume-at review`, stage log unchanged, no remote branch.
  - `test_publish_goes_ahead_once_the_recovery_is_logged`: after the recovery, publish moves review → publish.
  - `test_publish_refuses_a_legacy_hold_row_without_cause`.
- `test_launch.LaunchTest`:
  - `test_round_refuses_a_legacy_open_hold_and_names_the_recovery`: loop unchanged, no brief, no `hc send`.
  - `test_round_goes_ahead_once_the_recovery_is_logged`: review → correct after the recovery.
  - `test_resume_refuses_an_open_hold_and_opens_nothing`: no `hc run`.
  - `test_resume_goes_ahead_once_the_recovery_is_logged`.
  - `test_restart_is_not_refused_by_an_open_hold`: restart logs its own recovery after the hold.

## Evidence

Focused runs (nice -n 19, TMPDIR=/var/tmp): `test_loop_record` 87 tests OK before the change; `OpenHoldTest` 8 OK after. The new `test_closeout` and `test_launch` cases pass.

Model and mutant checks:
- `verify-factory-stage-log/check.py`: NoFaults 910 states and OneFault 3408 states, no rule breaks, exit 0.
- `verify-factory-stage-log/mutants.py`: exit 0, no `MISSED` lines.
- The model has no hold state (`grep -i hold` on `FactoryStageLog.tla` is empty). The new guard only removes publish, round and resume moves, so the rules still hold without it. Modelling holds is a follow-up if you want it.

Final gate (closeout.py gate, terminal `t7tk`, exited 0, `--gate-timeout 5400`). `builds/sk-xr6.96/gates.json` records every gate `exit: 0` at tip `6a101f8c0f05d0c9031ebedc1b02cca6291ce38c`:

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

Gate timestamps: check.py 06:01:16, stage-log check 06:01:18, mutants 06:02:02, merge-approval 06:11:01, both `run_tests` -s skills/dispatch/scripts and -s scripts 06:19, uv 3.9 runs 06:27. The whole run took about 26 minutes on a loaded machine.

Note: the merge-approval check ran about 9 minutes under load. My own standalone run hit a 600 s `timeout` (exit 124), which is not a verdict; the gate run is the verdict and it passed.

Gate side effect: the gate wrote `builds/sk-xr6.96/loop.md` and `gates.json` in the main checkout, as closeout does.

## Review notes

Ran `code-review` on `2d4ed3d..6a101f8` (Standards, Spec, Risk).

- **Standards:** no findings. The helper sits beside the other hold readers in `loop_record.py`. The refusal uses the `refused:` wording the closeout test helper already checks. The check runs before any lock or write.
- **Spec:** every Done-when item has a test (listed above). Every gate in the brief passed.
- **Risk:** the new code only reads. Wire formats and the `hold`/`recovery` record shapes are unchanged. `hold_refusal` fails open on any read or docket error, as the brief requires. The check is not under the loop lock, so a hold written between the check and the write is not seen. I accept that: the same is true of every other precondition in these scripts.
- **Fixed in review:** none needed. No Critical or Important findings.

## Open questions for you (not changed in this build)

1. **Ended builds keep their holds open.** `open_hold` follows the decided rule: a stage move does not close a hold, and `end` is a stage move. So a hold left open on a retired or abandoned build blocks publish, round and resume for any later build on the same ticket until someone logs a recovery into the old build's history. `build_stages` already scopes to the latest build after `end`. Recommend scoping `open_hold` to the entries after the last `end`. It changes a decided rule, so I have not done it.
2. **Usage-limit holds now need a manual recovery before `launch.py resume`.** Before this change, a successful resume logged the recovery itself. Now `resume` refuses after a `hold-limit` hold until the coordinator logs it, then resume logs its own. This matches the decision not to log recoveries automatically, but `go-queue.md`'s `ready_to_resume` path should say so. I only added the one-line refusal note.
3. **Paths still unguarded:** `launch.py start` and `go`/`prepare`. The brief did not list them. `tip_merge_round` calls `launch.py round`, so with an open hold it now gets the refusal through its existing "Could not send a fix round" error.

## Remaining work

None for the brief's scope, pending your answers to questions 1 and 2.

## Try it

None: no user-facing change.

## Terminals

- `t7tk` (`sk-xr6.96-gate`): the gate terminal. It exited 0 and is still listed. I left removal to you (`hc rm t7tk`). I started no test sessions.
