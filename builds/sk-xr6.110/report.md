# sk-xr6.110 report

Commit: cc5ea6d6 on perf/sk-xr6.110-split-tests (one commit). Passing HEAD for the recorded gates: cc5ea6d6b9b16c14eaab09e63ad183ee8c4c7b1e.

## What changed
- `run_tests.py`: a module with more than `SPLIT_OVER = 150` tests runs as `ceil(n / PART_SIZE=100)` parts. Part i of N is `run_tests.py --run-part MODULE i/N`, a child mode that loads the module, flattens its tests and runs `tests[i::N]` (every Nth). Each part is its own process with its own timeout and process-group kill.
- Failures name the module, part and test: `===== test_big part 2/4 =====`, the unittest FAIL/ERROR lines, and `FAILED: test_big part 2/4`. A timeout reads `test_big part 2/4: timed out after Ns`.
- Summary line: `Ran N tests in Ts across M modules in P processes, J jobs`.
- `AGENTS.md` (CLAUDE.md is a symlink): one sentence on the splitting.
- 5 new tests in `test_run_tests.py` (threshold and part count, counts add up, every test in exactly one part, failing part named, hung part named), written before the code.

## Choices
- Threshold: 150 tests, counted from the source (`def test` lines, no import), so new large modules split with no list. Only `test_closeout` (378) and `test_launch` (366) clear it; the next largest has 98, and 150 leaves room for growth before a module needing a split goes unnoticed. 100 tests per part gives 4 parts each, the shape measured in the ticket.
- Default jobs: kept at a quarter of the cores (4 on 16). It is the house cap for a shared machine; splitting adds parallelism within it without raising the load budget. `-j` still overrides.

## Evidence
- Test counts (discovery, both Pythons): before 1294 + 67; after 1299 + 67 (3.14 and 3.9 agree). The +5 are the new runner tests. The split runs also report 1299, so the parts add up to the unsplit count.
- Full pass of `skills/dispatch/scripts`, system Python 3.14, 4 jobs, nice 19:
  - Before (base copy under `/var/tmp/sk-xr6.110-split-tests`): 656 s, 1294 tests, load average 5.7 at start, 10.4 at end, other builds running.
  - After: 388 s (load 10.4 to 17.2). That is 41% less, not quite half. Wall time is bounded by 1664 s of CPU in the parts over 4 jobs, and by the other load.
- Three passes in a row, with `run_tests.py -s ~/dev/dotfiles/backup` looping beside them (350 passes, 0 failures): 372.8 s, 372.7 s, 401.1 s, all 1299 tests OK. Load average at start/end: 16.7/14.5, 14.5/15.1, 15.1/21.7. Other builds were also running.
- Gates, run through `closeout.py gate sk-xr6.110 --gate-timeout 5400` from `~/dev/utils/skills` at cc5ea6d6: all 8 passed (`gates perf/sk-xr6.110-split-tests: ok`). Commands, in order:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- No order or shared-state dependence showed up in the existing tests: every part passed on 3.14 (four times) and 3.9 (gate).

## Review notes
- Standards: one runner, no new abstractions; the child mode is a hidden flag of the same script, so there is no second file.
- Spec: all brief items met; the "about half" target reached 41% under heavy ambient load.
- Risk: the static count can undercount generated tests (none exist today); the parts' real counts are summed by the runner, so a miss shows as a different total, not a skipped test. A module with module-level setup runs it once per part.
- Unverified: 3.9 full-pass time and test total (gate passed; the gate does not record counts, discovery counts above confirm they match).
- The first full pass I started was an accident while editing; I stopped it by its task id.
- Terminals: gate terminal t85k (ended). Scratch before copy: `/var/tmp/sk-xr6.110-split-tests/` (left for the coordinator; logs there: before.log, after1.log, three.log).
