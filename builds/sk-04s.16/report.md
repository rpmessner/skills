# sk-04s.16 — Custom-step attempt history

## Changed

- `skills/dispatch/scripts/closeout.py` keeps the latest attempt in `steps` and moves prior attempts into `earlier_attempts`, oldest first. The first attempt omits `earlier_attempts`. Each new step entry adds `ended`, `seconds`, `timed_out`, and `limit_seconds` without changing `time` or the existing fields. Legacy entries retain their original fields.
- `skills/dispatch/scripts/launch.py` and `skills/dispatch/closeout.md` describe the current settings lookup and the result file. Step selection, execution order, timeout enforcement, and gate-fail logs are unchanged.

## Evidence

- RED at the `closeout.py` CLI using the existing fakes: retry history was absent after two failures and a pass; the first-pass record lacked all four timing fields; timeout records lacked the configured limit; an invalid history value was overwritten instead of being reported. Each failed as expected.
- GREEN: `nice -n 19 python3 -m unittest discover -s skills/dispatch/scripts -p test_closeout.py -k '*.CloseoutTest.test_*step*' -k '*.CloseoutTest.test_*retry*attempt*' -v` ran 23 tests and passed. It covers the RED cases, exact timestamp subtraction, both step points, preservation of a legacy record, and the existing `steps` readers. `git diff --check` passed. `docket check` returned valid with no errors and reported unrelated ticket warnings.

## Review

- **Standards — ready.** No findings. The change is confined to recording results around the existing executor, with CLI tests and no new dependencies. Did not review existing gate supervision or launch routing.
- **Spec — ready.** No findings. Two failed runs and the successful retry are three attempts, not six per-step attempts. The tests verify the latest and earlier order, first-pass shape, `seconds`, and timeout fields. Did not review how docket presents the results.
- **Risk — ready.** Fixed the review finding that malformed `earlier_attempts` could be treated as history and rewritten. A CLI test now proves the writer names the file and leaves it intact. Existing CLI tests and a legacy-record retry prove the additive contract (proof level 4). Also inspected the sibling docket reader: it defaults missing history and accepts optional timing fields; did not run that separate app. Receipts assume the existing single-coordinator workflow; simultaneous installs for the same ticket were not tested.

## Final gate

Commit and passing HEAD: `66de8fa775977c46e6c58eca850033124dda1df5`. Worktree clean. No remaining work in this build; no browser checks or test sessions were required.

Launched once in Herdr `t1044` from `~/dev/utils/skills`, with `TMPDIR=/var/tmp` and `nice -n 19` on the parent. It ran in the build worktree and exited 0:

```text
check_gate sk-04s.16: ok
gates feat/sk-04s.16-step-attempts: ok
```

`~/dev/utils/skills/builds/sk-04s.16/gates.json` records exit 0 for each command below, in order. This is the equivalent shell invocation from the main checkout:

```sh
cd ~/dev/utils/skills
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.16 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```
