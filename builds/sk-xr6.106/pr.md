## Summary

When main moves after you approve a PR, the factory now tells foreman's runner to regate the PR and merge it, instead of holding it with no rule. On 2026-12-25, in the runner's first live drive of skills, `closeout.py approved` refused sk-cmw and sk-gmv.5 for stale gates. The runner could only hold both as `missing-rule`.

```diff
 factory/factory.yaml  x-runner.rows, from awaiting_approve
+  27a: approval_gates_stale [approve_names_current_head, regate_passes] → merging   (approved, run_guarded_merge)
+  27b: approval_gates_stale [approve_names_current_head, regate_fails]  → reviewing (log_review, start_reviewer)
 verify-factory-stage-log
+  check.py requires both rows; mutants drop them or skip the regate (all caught)
 docs/specs/factory-runner.md
+  rows 27a/27b
```

Tickets: sk-xr6.106

## Evidence

- `mutants.py` catches all three new mutants: both rows dropped, the fail row dropped, and the regate guard removed so it goes straight to merging.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Changing `factory.yaml` pauses foreman's runner until its pin updates.
- Foreman has to implement the new event and guard before the runner uses these rows.
- Coordinators are unaffected.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
