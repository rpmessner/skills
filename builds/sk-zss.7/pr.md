## Summary

The Inbox notice for a merge without your Approve now names the rule that allowed it. On a no-review route, publish stops saying the pull request waits for your Approve. The sk-zss.5 live trial (form-engine PR 55) merged on `type_prototyping`, but its notice said "Merged by the personal rule" and publish printed the Approve lines.

```diff
 retire, typed merge notice
-  title: "Merged by the personal rule" (always)
+  title: by verdict: type_personal -> "Merged by the personal rule", type_prototyping -> "Merged by the prototyping rule"
-  dedupe: author + title + evidence
+  dedupe: author + ticket + evidence (an old-title notice for the same merge still counts)
 publish, no-review route
-  "Review in docket's Pull requests screen: <url>"; stage reason "pull request open for the owner's Approve"
+  "The pull request merges on the project's rule instead."; stage reason "pull request open; the project's rule merges it"
```

Tickets: sk-zss.7

## Evidence

- **Before:** retire after a prototyping merge filed "Merged by the personal rule" (`test_retire_notifies_after_a_prototyping_merge` red). A no-review publish printed the Review line.
- **After:**
  - The prototyping title is right, and the personal title is unchanged.
  - No second notice is posted when an old-title notice exists.
  - A no-review publish prints no Approve or Review line, and the review route still prints it (`test_quiet_steps` exact output).
- **Probe:** real `docket message ls --json` rows carry `author`, `ticket` and `evidence`, which the new dedupe uses.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Typed-merge notices: wording and dedupe.
- Publish output and the stage reason on no-review routes.
- Review routes are unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
