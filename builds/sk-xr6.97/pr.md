## Summary

A coordinator can now run a build's next fix round on a chosen model and harness: `launch.py round <ticket> --model <spec> --from <file>`. A stale `step_up` slot grant no longer blocks a fix round that doesn't step up. Today your instruction to run docket-ys4's fix round 6 in Claude Code had no supported path: `round` refused the grant, `restart` refused the reported build, and `round` couldn't choose a model.

```diff
 launch.py round <ticket> --from <file>
+                         [--model <provider/model|agy:model|claude:model|codex:model>]
+  explicit model wins over stuck-review and step-up for this round
+  same harness, live build: switch in place; terminal gone or harness change: new session, same worktree and space
+  a limited explicit model is refused before anything is written
 grant check
-  fix_round with a step_up grant -> refused ("slot granted to step_up, not fix_round")
+  fix_round with a live step_up grant -> redeem it, print one line; other pairs still refuse
 models.md: round --model and the explicit-model rules
```

Tickets: sk-xr6.97

## Evidence

- **Before:** the ys4 refusal `slot granted to step_up, not fix_round` reproduced in a test.
- **After:** six new `test_launch` tests cover
  - Claude Code starting on a Pi build whose terminal is gone;
  - an in-place switch on a live build;
  - `--model` winning over stuck-review;
  - a limited or malformed model refused with nothing written;
  - a `step_up` grant redeemed for a fix round.

  Selection without `--model` is unchanged.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- `launch.py round`, and only when `--model` is given or a `step_up` grant meets a fix round.
- Every other launch path is unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
