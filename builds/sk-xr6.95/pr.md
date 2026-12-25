## Summary

When main moves, the coordinator now regates the next pull request in line while it waits for your Approve, so it can merge as soon as you approve. The build also found that `approved` accepted gates run against an older main, so a pull request could be merged into a newer main untested. `approved` now refuses that.

```diff
 closeout.py approved / hand-over
   exact-head approval: unchanged
-  gates.json pass for the head: accepted whatever main it ran on
+  gates.json pass for the head AND base == the main fetched now
+    else: "gates ran against another base"; run regate
 closeout.md step 6
+  Early regate: when main moves, regate the next PR in line once per base
+  while it waits for Approve; tell the owner first if it fails
 verify-merge-approval: main is part of the world; ExactGates/VerifiedPin need the current base
```

Tickets: sk-xr6.95

## Evidence

- **Before:** `approved` exited 0 on a receipt from an older base. On 2026-12-23 it printed PR 350's pinned merge two merges behind main, and only a manual check caught it.
- **After:**
  - A regate with main unchanged lets `approved` pass without another gate run.
  - A later move of main makes it refuse. Another regate then lets it pass.

  Those are the new `test_closeout` test and three updated ones, which failed `0 != 2` before the fix.
- **Model check:** `verify-merge-approval/check.py` finds no rule breaks. `mutants.py` catches all 30 mutants, including two new base mutants.
- **Regate timeout fixed:** two regates timed out at 30 minutes on this check. Its model wrote `loop.md` through `os.fsync` thousands of times, and on the real disk (`TMPDIR=/var/tmp`) each sync waited on I/O. The model now stubs `fsync` while it runs. `test_verify_merge_approval_world.py` fails without the stub. Under the gate runner the check now takes 191 s.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Every coordinator merge: `approved` and `hand-over` now need a gate record at the current main.
- `queue` is unchanged, and so is the dotfiles merge guard.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
