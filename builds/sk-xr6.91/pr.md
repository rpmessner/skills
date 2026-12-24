## Summary

When a fix round's new commit is published to its open pull request, any slot request still waiting for that build's next turn is dropped, because the new head supersedes it. Today that stale request stays in docket's queue. If it's granted and not used, the grant lapses and pauses the whole project, as sk-xr6.78 did on 2026-12-23.

```diff
 closeout.py publish (an open PR's head moves, by Git's push result)
+  waiting or granted fix_round / resume / step_up / after_pick asks for this build
+    -> docket hold <ticket> --waits-on <PR URL>   (removes the ask)
+    -> loop note "Dropped finishing slot asks: …; superseded by <PR> at <head>"
   same-head publish: unchanged
 launch.py round: releases only that PR hold before asking for a slot
 merge + retire: releases the PR hold (existing path)
```

Tickets: sk-xr6.91

## Evidence

- **Before:** a waiting fix round survived the republish. The CLI test failed with "the waiting fix round survived the republish".
- **After:**
  - the ask is gone after a new-head publish, and a same-head publish leaves it;
  - a later round releases only that hold and asks again;
  - retire releases it;
  - no `hold` row reaches the stage log, so Foreman sees no open hold.

  These are 94 focused `test_closeout` tests.
- **Review:** in round 1 the drop wrote a factory `hold` row that nothing closed. Round 2 writes a loop note instead.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- `closeout.py publish` for an open PR whose head moves.
- `launch.py round` start.
- Docket queue state for that build only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
