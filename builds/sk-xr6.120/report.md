# sk-xr6.120 — Failed regate fix round

## What changed

`skills/dispatch/scripts/launch.py` now admits an explicit `round --from` on an in-review pull request when the latest gate check in its current merge stage failed on a detached merge of the build head, the numbered failure log exists, and `gates.json` is absent. The coordinator supplies findings citing the log; launch does not create findings, send automatically, or change the PR. The usual slot and terminal checks still apply. `skills/dispatch/closeout.md` documents the recovery and the fresh Approve required for the changed head. `closeout.py`, approval checks, and factory stage transitions are unchanged.

## Evidence

- RED: `python3 skills/dispatch/scripts/test_launch.py LaunchTest.test_round_sends_findings_after_a_failed_regate_without_changing_the_pull` failed at `launch.py round` with exit 2 (`cannot resume pickup in_review`). GREEN: the same test passed; its resulting brief cites the supplied failure log, the existing terminal receives it, the worktree head stays pinned, and no PR operation runs.
- Focused run: `python3 skills/dispatch/scripts/test_launch.py LaunchTest.test_round_sends_findings_after_a_failed_regate_without_changing_the_pull LaunchTest.test_round_refuses_stale_regate_failure_with_a_good_receipt LaunchTest.test_round_refuses_open_pull_without_a_regate_check LaunchTest.test_round_refuses_when_a_later_gate_pass_superseded_the_regate_failure LaunchTest.test_round_refuses_an_ordinary_gate_failure_on_the_pull_head LaunchTest.test_refused_round_leaves_loop_and_brief_untouched RoundPickupTest` — 10 tests passed. `docket check` from main returned `valid: true` with unrelated backlog warnings.

## Review notes

Reviewed `bc0aa6f79599d966dd02cac2bf32f2a2de80a5d2...8654875a2184ca18d1684fc8a77e7f66781c0072` in order:

- **Standards:** No findings. The evidence reader is separate from the pickup decision and uses the existing stage log and round path. No new stage or transition.
- **Spec:** No findings. All three ticket cases are covered. A later pass and an ordinary gate failure are also refused. Findings are coordinator-authored as specified; no automatic send. Conflicts and failures without a recorded trial gate keep their existing recovery path.
- **Risk:** No Critical or Important findings. The exception changes round admission, not approval or publication; the CLI test proves the head is unchanged and no PR operations run, and the merge-approval verifier passed. If the detached trial commit has already been pruned, the exception refuses rather than inferring a regate from an old log. Simultaneous launch/regate on the same PR and a real GitHub PR were not exercised; the tests use the existing CLI fakes and real local Git objects. No UI or preview was in scope.

## Final gate

Commit and passing HEAD: `8654875a2184ca18d1684fc8a77e7f66781c0072`. No remaining implementation work. Worktree is clean. Herdr terminal `t99q` exited 0; no test-agent terminals were started. The receipt at `~/dev/utils/skills/builds/sk-xr6.120/gates.json` names that HEAD and records exit 0 for each gate, in order. The command ran from `~/dev/utils/skills`:

```sh
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.120 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

```text
check_gate sk-xr6.120: ok
gates fix/sk-xr6.120-regate-round: ok
```
