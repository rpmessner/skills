## Summary

Close-out now accepts a merge that docket allows by project settings, but only for a build that saved a copy of its rules at launch (sk-04s.2), and only at the exact head docket named. Anything else still waits for your Approve. No project follows settings yet; docket-n0r.10 turns the first one on, and it now waits on sk-04s.10.

```diff
 closeout.py
+  read_build: rule_copy = loop.md has "- Rule copy: saved|existing"
+  require_approval: settings_allowed allowed only for `approved <ticket>` with rule_copy,
+                    approved true, head == pinned == live, approved_at null
   (approved --pull, hand-over, queue, no copy, other heads, unknown reasons → still need Approve)
 verify-merge-approval  world + check + 5 mutants for settings_allowed and the rule copy
```

Tickets: sk-04s.6

## Evidence

- **Tests:** with a saved or existing copy, approved prints the pinned merge for the exact head. It's refused with no copy, at another head, with an owner time, for an unknown or miscased reason, with extra fields, or after the head moves. hand-over and queue refuse.
- **Model check:** "no rule breaks". All 35 mutants caught, 5 of them new.
- **Merge guard:** the dotfiles merge guard already accepts `settings_allowed` and refuses an owner time.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** one-way, in effect. Once a project follows settings, merges can happen without your Approve.

**Blast Radius:**
- The merge path in every project.
- Today only docket can answer `settings_allowed`, and no project follows settings.
- `closeout.py` is a protected path.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
