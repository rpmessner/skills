# Review: sk-xr6.110 at cc5ea6d

## Spec
- A module with more than 150 tests, counted from source, runs as `ceil(n/100)` parts: every Nth test, each in its own process with its own timeout. Today that's `test_closeout` (378) and `test_launch` (366), at 4 parts each. New large modules split automatically.
- A failure names the module, part and test. A hung part is named with its timeout.
- Counts: 1294 + 67 before and 1299 + 67 after on both Pythons. The +5 are the new runner tests, and the split runs report the same total.
- Time: a full dispatch pass drops from 656 s to 388 s, 41% less, under heavy load (10 to 17).
- Three passes in a row beside a looping dotfiles suite: 373 s, 373 s and 401 s, all green.
- No order dependence surfaced, across four 3.14 runs and the 3.9 gate.

## Standards
- One script. The part mode is a hidden flag of `run_tests.py`. Tests were written first.
- The job count stays at a quarter of the cores.

## Risk
- A module-level setup now runs once per part.
- The static count would miss generated tests, but the summed total would show the difference.

Result: pass.
