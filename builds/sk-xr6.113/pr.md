## Summary

go-state's tests no longer fail when the machine's /tmp is over 70% full. go-state.py reads its /tmp warn fraction from `GO_STATE_TMP_WARN_FRACTION` (default unchanged, 0.70), and the test subprocesses set it above 1, so the host's fill level can't turn an empty board into `work` (sk-xr6.113).

```
go-state.py
- TMP_WARN_FRACTION = 0.70
+ TMP_WARN_FRACTION = float(os.environ.get('GO_STATE_TMP_WARN_FRACTION', '0.70'))

test_go_state.py
  run_script(..., tmp_warn='2')   → env GO_STATE_TMP_WARN_FRACTION=tmp_warn
  direct go-state run             → env GO_STATE_TMP_WARN_FRACTION='2'
+ test_subprocess_warning_reaches_the_report_when_the_threshold_is_forced (tmp_warn='0')
```

## Evidence

- On 2026-12-26 a docket trial filled /tmp to 72%. PR 395's regate failed 11 test_go_state tests, and plain main failed 59, all expecting exit 4 (empty board) and getting 0.
- Before this change, at 72% /tmp: `FAILED (failures=59)`. After it: `Ran 91 tests ... OK`. Also OK with the host env forced to `GO_STATE_TMP_WARN_FRACTION=0`.
- All eight repo gates pass at b7fefb9e (`builds/sk-xr6.113/gates.json`).

## Merge Danger

**Door:** two-way. The default threshold and real go-state output are unchanged; reverting restores the old test behaviour.

**Blast Radius:** go-state.py's import (a new optional env var) and test_go_state.py. A non-numeric value exported by hand would fail go-state at import; nothing sets it outside the tests.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
