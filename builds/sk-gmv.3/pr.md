## Summary

Dispatch no longer computes or writes build scores. The dispatch audit you accepted found the scores feature had one commit, no fixes and no reader. You chose this as the first deletion on 2026-12-24 (sk-q-e282f24dcfeade86).

```diff
-skills/dispatch/scripts/scores.py, test_scores.py
 loop_record.py
-  SCORES_PREFIX, score_config, build_stages, _publish_minutes, measure_scores, append_scores
 closeout.py retire
-  append_scores(...) after retire
+  latest_build_stages(): the retire --abandon guard's lookup, moved here unchanged
 closeout.md
-  retire appends Scores and runs scores.py
```

Tickets: sk-gmv.3

## Evidence

- `rg` finds no remaining caller of any deleted name. Foreman's code reads no `- Scores:` lines; only old `builds/*/loop.md` data has them.
- **Focused runs:**
  - retire, abandon and design tests in `test_closeout`: 102 tests;
  - `test_loop_record`: 97 tests;
  - `test_isolated_imports`.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass. They ran with `XDG_STATE_HOME` unset because of the test leak in sk-xr6.103.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Retire stops appending `- Scores:` to `loop.md`.
- The `retire --abandon` guard is unchanged.
- `factory.yaml`'s scorer declarations stay, now unread.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
