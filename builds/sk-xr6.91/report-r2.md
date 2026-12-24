# sk-xr6.91 report (round 2)

Status: complete for the round-2 finding. No new commit was needed; the fix is already on the branch.

## What changed
Round 2 asked that the republish drop stop writing a factory `hold` row. Commit `56d7408` (on top of `11df5fc`) already does this:
- `settle_publish_holds` no longer calls `factory_event(..., 'hold', cause='owner')`. It records one plain loop note through `launch.note`: `- Dropped finishing slot asks: <ticket job>...; superseded by <PR URL> at <head>`. `loop_record.py` has no kind that fits a queue drop, so this is a plain loop note. Its text has no `hold` event, so the stage log and Foreman do not read it as a hold.
- The docket queue hold (`docket hold --waits-on <PR URL>`, with the reason `REPUBLISHED_SLOT_HOLD`) is unchanged. Release on merge (`closeout.py` ticket merge path, `docket release` when `waits_on` equals the merged URL) and on `launch.py round` (`start()` resume path, before the slot ask) are unchanged.
- Tests in `test_closeout.py` now assert: no `hold` event in the stage log after a republish drop; the note present once; release on retire and on a later round; same-head publish and another ticket's ask untouched.
- `go-queue.md` → Slots: one line saying never use `docket slot launch-failed` for a finishing ask no longer needed. `closeout.md`: the drop is described as a queue hold with a loop note.

## Evidence
- Focused run: `python3 -m unittest test_closeout -k republish -k same_head -k new_head -k later_round -k publish` in `skills/dispatch/scripts`: 94 tests, OK.
- Gates via `closeout.py gate sk-xr6.91` in Herdr terminal `t7rv` (`TMPDIR=/var/tmp`, `hc run --bg`, `hc wait` exit 0). Terminal output: `check_gate sk-xr6.91: ok`, `gates fix/sk-xr6.91-drop-stale-ask: ok`.
- Gate command list (in order, each `--gate`):
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- Passing HEAD: `56d7408ee0aafdf6e0e5ad169afaf726b50c692b`. Worktree clean at that HEAD.
- Porcelain push parsing (`a.moved_pr_head`) is exercised by the real local-remote republish tests above. A direct probe was blocked by the push guard (it rejects `-q` and `--porcelain` in the push form), so I did not run it by hand.

## Review notes
- Standards: no issues beyond the note format above; the note follows the existing `note()` pattern (`Reviewed`, `Retiring design tip`).
- Spec: round-2 finding met by `56d7408`; the brief's Allowed scope held (`launch.py`, `closeout.py`, the two tests, the two docs). Nothing outside it changed in this round.
- Risk, fixed: none needed this round.
- Risk, open (unverified): `settle_publish_holds` drops a finishing ask on a ticket that already has a different docket hold. `docket hold` is a write that may replace the existing reason, and a later release would then clear the owner's hold. The ask being dropped should normally be gone when a hold exists (a hold drops waiting asks), so this is a narrow race. I did not change it: docket's replace behavior is not verifiable offline. Suggest the coordinator decide whether a guard (skip the drop when `holds` has the ticket) is wanted.
- Concurrency: the drop and the hold happen under `ask.checkout_lock()`, as before.

## Remaining work
None for round 2. Open item above is for the coordinator to decide.

## Try it
Not user-facing. No preview, no walkthrough.
