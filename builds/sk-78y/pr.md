## Summary

This ports the useful changes from the work fork onto main, without anything work-specific. It includes your two decisions: drop five rarely used skills, and make state machines binding, with XState v6 in the browser.

```diff
 dispatch
+  Claude Code builds start with --autocompact 150000
+  brief guidance: batch independent reads and checks, start from named line ranges, send long output to a file
+  coordinator-start derives a valid terminal name from a repo name
+  publish waits for GitHub to show the pushed PR head before going on
 design-pack
+  check-mermaid.cjs: draws every ```mermaid block in a headless browser
 walkthrough
+  record at a chosen size (e.g. phone width) and press keys; skip Playwright versions with no installed browser
 catalog
-  ask-sonner, migrate-to-shoehorn, scaffold-exercises, setup-pre-commit, git-guardrails-claude-code
+  [[drop]] entries with reasons (always-on budget about 4109 -> about 3740 tokens)
 principles/state-machine-skeleton
-  guidance
+  binding for stateful features; XState v6 in the browser
```

Tickets: sk-78y

## Evidence

- **Ports:** each one carries its fork test, adapted, and each failed before the change. Examples:
  - check-mermaid: `Cannot find module`, then 4/4;
  - walkthrough: 11 of 15 failing, then green;
  - coordinator-start: 4 new tests;
  - publish head wait: 3 new tests.
- **Claude Code start command:** `claude --model claude-haiku-5-5 --permission-mode auto --autocompact 150000 …` (`test_claude_builds_compact_at_150000_tokens`).
- **Privacy:** the diff and commit messages contain no work project, employer or work path.
- **Not taken:** the fork's model choices, its private path check, interview cards, and linked-repo and work-branch rules.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, the dispatch and `scripts` suites on both Pythons, and the walkthrough and design-pack node tests, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Every Claude Code build, through compaction.
- Every publish, through the head wait.
- Five skills stop loading in all sessions; they stay in the pinned sources.
- Reviews treat a missing state table as a finding.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
