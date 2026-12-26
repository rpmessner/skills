## Summary

The README now tells contributors when a skill may add a script. This closes epic sk-gmv (keep skills lean): it deleted the scores, the capture checks and the one-time worktree move, and added the script rule (sk-gmv.1). The rule is the only part of the epic a README reader needs.

```diff
 README.md  Add or change a skill
+5. Write instructions as prose by default. Add a script, or a check inside one, only for one of the four
+   reasons in the script rule: an irreversible action, state shared between agents, strict validation or heavy parsing.
```

Tickets: sk-gmv.7

## Evidence

- **Gate:** `python3 scripts/check.py` passes, including its README link check.

## Merge Danger

**Door:** two-way

**Blast Radius:** README only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
