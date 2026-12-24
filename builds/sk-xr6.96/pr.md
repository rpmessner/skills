## Summary

`closeout.py publish` and `launch.py round` now refuse while the build's stage log shows a hold with no recovery after it, and print the recovery command to log first. On 2026-12-24 I released sk-cez's hold in docket without logging a recovery. Its publish then moved the stage while the record still showed it held, and Foreman reported two disagreements (sk-x1e, sk-jbc).

```diff
 loop_record.py
+  open_hold(text): the last `hold` event with no later `recovery` (legacy rows count; stage moves don't close it)
+  hold_refusal(ticket): "row N holds <stage>; first run: loop_record.py event <t> recovery --outcome resume --resume-at <stage> …"
 closeout.py publish   + refuse (exit 2) before any lock or effect
 launch.py round       + refuse (exit 2) before any lock or write
 launch.py restart, resume: unchanged; each logs its own recovery (resume is the way back after hold-limit)
```

Tickets: sk-xr6.96

## Evidence

- **Before:** with a hold and no recovery, publish and round ran straight through.
- **After:**
  - Publish and round exit 2 and name the row and the recovery command. Nothing is merged, pushed, sent or logged.
  - Both go ahead once the recovery is logged. A legacy hold row with no `cause` also counts.
  - `hold-limit`, `reset-limit` and `resume` together reopen the session and close the hold, and restart is never refused.
  - `OpenHoldTest` (8 cases) covers the reader.
- **Review:** in round 1 resume was guarded too. Round 2 removed that, because resume writes its own recovery.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Coordinator publishes and fix rounds in every repo using dispatch.
- They are refused only when the stage log has an open hold. The fix is to log the printed recovery command.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
