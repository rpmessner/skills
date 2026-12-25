## Summary

A fix round can now start on a leftover `resume` slot grant, as sk-xr6.97 let it start on a leftover `step_up` grant. docket-nwi.52 and docket-nwi.53 each hold a `resume` grant from an old usage-limit ask. Docket keeps reissuing it, so their merge rounds could never start.

```diff
 launch.py round, grant check
-  fix_round + live step_up grant -> redeem; any other job -> refuse
+  fix_round + live step_up or resume grant -> redeem (prints which); any other job -> refuse
```

Tickets: sk-xr6.98

## Evidence

- **Before:** `test_resume_grant_covers_a_fix_round` failed with `slot granted to resume, not fix_round`, the docket coordinator's refusal.
- **After:** the `resume` grant is redeemed and the round is sent. The `step_up` test still passes, and an `after_pick` grant still refuses.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Fix rounds on tickets holding a `step_up` or `resume` grant.
- Every other grant check is unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
