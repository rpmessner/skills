## Summary

The README now says how a pull request merges in each kind of project. It no longer says every PR waits for your Approve. This is the README update for closing the sk-zss epic ("Merge rules follow project type"), whose last code merged in PR 361.

```diff
 README "From idea to merge", Publish row
-  Ryan approves that specific PR on docket's Pull requests screen before merge.
+  Docket picks the merge route from the project's type: production waits for Ryan's Approve;
+  personal, prototyping or records-only PRs merge without review on docket's verdict for the pushed head,
+  and retire posts an Inbox notice with the link, head and revert steps.
 README coordinator line
-  merges approved PRs
+  merges PRs once Ryan approves them or docket's project rule allows it
```

Tickets: sk-zss.8

## Evidence

- `python3 scripts/check.py`: 0 errors.
- The wording follows `skills/dispatch/closeout.md` step 6 (`records_only`, `type_personal`, `type_prototyping`), and today's live trial: form-engine PR 55 merged on `type_prototyping` and posted an Inbox notice.

## Merge Danger

**Door:** two-way

**Blast Radius:** the README only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
