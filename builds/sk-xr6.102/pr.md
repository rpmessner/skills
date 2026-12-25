## Summary

An owner chat with a plan waiting for your yes files a confirm card in docket with the plan file attached, instead of asking in chat. On 2026-12-24 you corrected form-engine's owner chat for asking you to approve a plan in chat (fe-q-c5abc72382c57522 on fe-zrt). It had followed Claude Code's prompt.submit plan note ("Reply in one sentence, and change nothing else until they tell you to start").

```diff
 dispatch/chat.md
+  Plans wait on a card: ask.py question <ticket> --kind confirm … with the plan file as --evidence;
+  never ask for the yes in chat; the plan sidebar only shows the plan; this wins over the harness note
```

Tickets: sk-xr6.102

## Evidence

- **Trial:** a fresh Claude Code Haiku session was given the rule, the harness note and a plan request. It answered that it files a confirm card with the plan file as `--evidence`, and that "the owner's yes comes back through that card, not in chat".
- `docket question new --help` confirms the flags.
- **Gate:** `python3 scripts/check.py` passes.

## Merge Danger

**Door:** two-way

**Blast Radius:** owner chats in every dispatch repo.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
