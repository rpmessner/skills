## Summary

A busy machine no longer fails an unrelated PR's tests in `test_coordinator_start`. Its hang test ran `coordinator-start`, which stops itself after 9 seconds, under a 10-second test timeout, so about one second of margin decided the result. On 2026-12-25 that failed PR 382's regate and cost a full test pass on the queue holding docket-n0r.3.

```diff
 coordinator-start
-  signal.alarm(9)
+  signal.alarm(int(os.environ.get('COORDINATOR_START_ISSUE_DEADLINE', '9')))   # test hook; production unchanged
 test_coordinator_start.py
+  hang tests set the script's deadline to 5 s
-  subprocess timeout 10 s
+  60 s backstop, which fires only if the script ignores its deadline
```

Tickets: sk-xr6.111

## Evidence

- **Before:** the hang test took 9.04 to 9.08 s at load 12 to 18, against a 10-second limit.
- **After:** three loaded passes, all 83 tests OK at load 17 to 20. Each hang test ends at its 5-second deadline, and the normal path takes 0.14 s.
- **Still catches hangs:** with the deadline removed, both hang tests fail.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:** one test file, plus an environment hook that defaults to today's 9 seconds.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
