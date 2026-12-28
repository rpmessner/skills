# sk-biw, step 5: budget pin

Commit `173367ef` updates the legacy always-on size pin in `scripts/test_check.py` from 2130 to 2128. The coordinator’s merge `e276a058` is its parent.

Reproduced `2128 != 2130` before the edit. Afterward, `cd scripts && nice -n 19 taskset -c 0-3 python3 -m unittest test_check` passed all 15 tests, and `git diff --check` passed. No full suite rerun.
