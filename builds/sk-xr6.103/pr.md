## Summary

The dispatch tests no longer read this machine's real model-limit marks when `XDG_STATE_HOME` is set, so gates pass the same in every terminal. After the 2026-12-25 terminal restart (Omarchy 7.3.10-6), new shells export `XDG_STATE_HOME`, and PR 366's regate failed 86 `test_closeout` tests. Three test modules isolated `HOME`, `XDG_CONFIG_HOME` and `XDG_DATA_HOME`, but not the state dir that `model_fallback.STATE` honours.

```diff
 test_closeout.py, test_instruct.py, test_ask.py  (setUp env)
+  XDG_STATE_HOME=<test root>/state, XDG_CACHE_HOME=<test root>/cache
```

Tickets: sk-xr6.103

## Evidence

- **Red:** with `XDG_STATE_HOME` exported, the retire test failed with "pi --list-models … exit status 1". It passes after the fix.
- **Exported and unset:** the dispatch suite (1294 tests) and the `scripts` suite (64 tests) pass both ways.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and both suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:** test setup only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
