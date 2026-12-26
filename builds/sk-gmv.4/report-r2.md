# sk-gmv.4 report (round 2): delete the one-time worktree move

**Status: partial.** The change is committed and gates 1–4 pass. Gate 5 fails, and the same test fails on the base commit, so it is not caused by this change. Gates 6–8 have not run. The gate run at HEAD a14e0961 did not pass.

## What changed

Commit `a14e0961` on `chore/sk-gmv.4-delete-worktree-move` (3 files, +37 −457):

- `skills/dispatch/scripts/worktree_sweep.py`
  - Removed `--move`, `move_tree`, `pi_rewrites`, `brief_rewrite`, `dependent_rewrites`, `FileRewrite`, `has_agy_conversation`, `MigrationRefused`, `write_file`.
  - Also removed helpers only the move used: `write_record`, `private_file`, `record_checkouts`, `destination`, the `Loop.checkout` field, and the `legacy` and `migrate` parameters. The `not legacy`, `destination`, `migration` and `no migration` rules are gone.
  - Added the rule `unmerged` → keep, "not merged into the remote base". Without it, a published, idle, unmerged worktree with no loop would have no matching rule.
  - The summary line is now `Summary: remove=N keep=N`.
  - The merged-worktree removal path is unchanged.
- `skills/dispatch/scripts/test_worktree_sweep.py`: removed the move tests and `MovedBuildTest`. Added `test_published_unmerged_worktree_is_kept`. `test_sweeps_linked_code_against_its_configured_work_branch` now runs without `--move` and asserts the recorded worktree is kept. 11 tests, all pass.
- `skills/dispatch/recovery.md`: removed the move paragraphs and the `--move` and read-only checkout text. Kept a note that `Moved from` is still read for existing records.

## Evidence

- Caller check (`grep` excluding `builds/` and `tickets/`): no remaining callers of the deleted names. The only matches are `remove_tree`, which is unrelated and contains the substring. Dotfiles, docket, form-engine and foreman do not call `worktree_sweep`.
- Read-only dry run on `~/dev/utils/skills`: exit 0, `Summary: remove=0 keep=11`. No `--apply`, no `--move`, no worktree touched.
- `python3 -m unittest test_worktree_sweep`: 11 tests OK.

## Review (code-review, inline)

- **Standards:** no unused imports after the edit; Python 3.9 compatible; no new scripts.
- **Spec:** matches the brief. Two extra deletions were required because only the move used them.
- **Risk:** the public `--move` flag now exits 2. No outside callers exist. Removal path logic is unchanged.
- Findings: none.

## Gates

Run via `closeout.py gate sk-gmv.4 --gate-timeout 5400` from `~/dev/utils/skills`, with the eight commands in brief order.

| # | Command | Result |
|---|---|---|
| 1 | `python3 scripts/check.py` | pass (exit 0, 0 errors) |
| 2 | `python3 .claude/skills/verify-factory-stage-log/check.py` | pass (exit 0) |
| 3 | `python3 .claude/skills/verify-factory-stage-log/mutants.py` | pass (exit 0) |
| 4 | `python3 .claude/skills/verify-merge-approval/check.py` | pass (exit 0) |
| 5 | `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts/` | **FAIL**: 86 failures, all in `test_closeout` |
| 6 | `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts` | not run (gate stopped at 5) |
| 7 | `uv run --python 3.9 ... -s skills/dispatch/scripts/` | not run |
| 8 | `uv run --python 3.9 ... -s scripts` | not run |

Gate 5 log: `~/dev/utils/skills/builds/sk-gmv.4/gate-fail-1.log`. Every failure is `AssertionError: 2 != 0: launch: Command '['pi', '--list-models']' returned non-zero exit status 1`, raised from `test_closeout.py` `launch()`. `sweep` tests pass in that run.

Pre-existing check: `test_closeout.CloseoutTest.test_approved_records` fails the same way on the base commit `afbb56ef`, exported to scratch (`git archive`). `pi --list-models` exits 0 from my shell, so the failure is in the test's environment, not in `pi` itself. Not investigated further; `test_closeout.py` is outside this build's allowed files.

The gate is therefore **not passing at HEAD a14e0961**. The recording command has not been run.

## Remaining work

1. Decide how to handle gate 5. It fails on base too, so it needs a fix outside this ticket. Options: fix the `test_closeout` `pi` environment in its own ticket, or record the baseline failure and accept it for this ticket.
2. Run gates 6–8 once gate 5 is resolved or accepted.
3. Then record the gates at the final HEAD with `closeout.py gate sk-gmv.4 --gate ...`.

## Follow-ups for the coordinator to file

- `skills/dispatch/scripts/loop_record.py` `worktree_rewrite` now has no callers. `loop_record.py` was off limits for this build, so I left it.
- The moved-build coverage removed with `MovedBuildTest` (resume, restart and retire at the old cwd) is gone. The `Moved from` reading code in `launch.py` and `closeout.py` is still live. Those tests should be rebuilt on a hand-written `Moved from` record in a follow-up.
- `test_closeout` pi environment failure (see Gates above).

## Commit

- `a14e0961` chore(sk-gmv.4): delete the one-time worktree move from worktree_sweep
