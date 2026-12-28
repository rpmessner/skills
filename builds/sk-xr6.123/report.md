## What changed

Commit `4ad047f3c54e478f8138b950da2a71b00c0a72e5` extends two CLI tests in `skills/dispatch/scripts/test_launch.py`. The launcher already behaves as intended on the brief's base. No production code or docs changed.

- `test_design_round_requires_design_grant`: a filled mockups-only brief given a `new` grant exits 2 with `slot granted to new, not design_round`. It makes no slot ask, redeems nothing and starts no terminal. Once capacity lists `design_round`, the same preparation redeems `design_round` with the grant ID and starts the build.
- `test_sol_step_up_stays_on_sol_while_astra_is_limited`: a live Sol build at the step-up threshold with Astra marked limited and a prior report asks for `fix_round`, redeems that grant, sends the new brief without changing models and leaves the old report intact.

## Docket follow-up

The reported wrong `new` grant comes from `docket-nwi.66` as cited in `sk-xr6.123`. In the reproduction, fake capacity supplies an unexpired `new` grant while ready reports `needs_design/missing` and the prepared brief says `Design round: mockups only`. The launcher refuses the grant rather than consuming it. Installed `docket slot ask --help` accepts only `fix_round|resume|step_up|after_pick` and says that new starts and design rounds join automatically. This establishes what the launcher does with the wrong grant, not why real Docket issued it. The coordinator will route the issuance issue to Docket. No real ticket slot was asked for or redeemed.

## Evidence

From `skills/dispatch/scripts`, five focused checks passed, including ordinary `new` redemption, enforced `design_round` redemption and the existing `step_up` grant case:

```sh
python3 -m unittest -v \
  test_launch.LaunchTest.test_design_round_requires_design_grant \
  test_launch.LaunchTest.test_enforced_design_round_redeems_its_own_job \
  test_launch.LaunchTest.test_sol_step_up_stays_on_sol_while_astra_is_limited \
  test_launch.LaunchTest.test_stale_step_up_grant_covers_a_fix_round_that_does_not_step_up \
  test_launch.LaunchTest.test_plain_new_start_redeems_before_running_with_launch_label
```

Both tests pass on the unchanged launcher. In a disposable archive of the base, bypassing the design grant mismatch check made the wrong-grant start return 0 instead of 2. Keeping step-up enabled despite the Astra limit made the round fail with `slot granted to fix_round, not step_up`. Each altered launcher failed its corresponding test; the archive was removed. `git diff --check` passed. Offline `docket check` returned `valid: true`, with unrelated ticket warnings.

## Review

- **Standards — Ready.** Existing subprocess CLI tests, existing fakes at the Docket/Herdr boundaries, literal expected jobs and IDs. No findings or exclusions.
- **Spec — Ready for the coordinator-confirmed test-only scope.** Both requested cases are covered. Live Docket grant issuance remains a separate issue; the fakes do not verify it.
- **Risk — No runtime change.** The diff only changes test fixtures and assertions. The ordinary grant and stale-grant focused checks passed; live Docket scheduling was outside this build.

## Final gate

Herdr terminal `t9n6` exited 0. Output: `check_gate sk-xr6.123: ok` and `gates fix/sk-xr6.123-grant-jobs: ok`. Receipt `~/dev/utils/skills/builds/sk-xr6.123/gates.json` records exit 0 for all eight commands at `4ad047f3c54e478f8138b950da2a71b00c0a72e5`. Worktree clean. No test-session terminals started.

Command from `~/dev/utils/skills`, under `nice -n 19`:

```sh
TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.123 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```
