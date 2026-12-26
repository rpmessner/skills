## Summary

The README and `CLAUDE.md` now say which agents the house skills support. Builds run on Claude Code, Pi, agy and Codex; coordinators and chats run on Claude Code or Pi. You read "Claude Code and pi" in the README and couldn't tell whether agy and Codex support had landed. Builds have run on agy since December 17, on Claude Code since December 23 and on Codex since December 24.

```diff
 README.md
-# House skills for Claude Code and pi
+# House skills for Claude Code, Pi, agy and Codex
+## Supported harnesses   (harness × builds / coordinators / chats)
   Build one slice row, dispatch line: "builds", not "pi builds"
   Install: Claude Code reads ~/.claude/skills/; Pi, agy and Codex read ~/.agents/skills/;
            skills marked disable-model-invocation run only when you name them
 CLAUDE.md
-  Claude Code and pi
+  Claude Code, Pi, agy and Codex
```

Tickets: sk-0kq.15

## Evidence

- **The table matches the code:** `HARNESSES` in `model_fallback.py` is pi, agy, claude and codex. `coordinator-start` offers claude and pi for coordinators and chats. `pi/house-guard/` has the agy and Codex hook adapters.
- **agy probe:**
  - A fresh agy session listed the house skills from `~/.agents/skills`.
  - The ones it left out carry `disable-model-invocation: true`; Claude Code hides those too.
  - It read a flagged skill (`tight-spec`) by path when asked.
- **Codex:** reading `~/.agents/skills/` comes from its documentation, not a probe.
- **Gate:** `python3 scripts/check.py` passes.

## Merge Danger

**Door:** two-way

**Blast Radius:** docs only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
