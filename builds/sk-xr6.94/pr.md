## Summary

When a build running in Claude Code hits its own usage limit, `launch.py fallback` now records the limit and marks the model limited, the way it already does for agy. Before this, such a build stopped with "inspect stopped build" and the coordinator worked it out by hand. sk-xr6.92's review found that gap.

```diff
 launch.py fallback <ticket>
   pi: switch model in place (unchanged)
   agy: mark limited, name next model (unchanged)
+  claude-code, live, status error:
+    limit line above the editor, or hc's native error, matches CLAUDE_LIMIT
+    -> Usage limit + Fallback attempt notes, claude:<model> marked limited,
+       "new launches will use <next>"; the coordinator restarts the build
+  no match: "inspect stopped build" (unchanged)
 model_fallback: CLAUDE_LIMIT, from the installed bundle's strings; LIMIT unchanged
```

Tickets: sk-xr6.94

## Evidence

- **Before:** the limit test failed with `launch: inspect stopped build: hc get t9`.
- **After:**
  - The limit test prints `marked claude:claude-haiku-5-5 limited; new launches will use claude:claude-sonnet-5-5`.
  - A Claude Code error that isn't a limit still says "inspect stopped build".
  - A Pi or agy error that quotes Claude Code wording isn't taken as a limit. That test was red against the round-1 pattern.
- **Limit text:** read from `/usr/lib/claude-code/claude` (`You've hit your session limit`, `You've hit your limit`, `Usage limit reached`). No real limit was triggered.
- **Review:** round 1 widened the shared `LIMIT` pattern used for Pi and agy. Round 2 restores it.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:** `launch.py fallback` for live Claude Code builds in `error`, and the `limited.json` marks for `claude:` models. Pi and agy detection is unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
