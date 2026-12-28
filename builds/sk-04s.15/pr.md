## Summary

New builds, coordinators and chats start on the models the owner picks on docket's Model defaults page (`docket model-defaults show --json`, `next.*.model.id`). Before, they used defaults written in skills files (sk-04s.15).

```
launch.py
+ docket_build_model(): v1 next.builds.model.id, or None
  prepare/adopt/start: baseline only (no --model, --complex, --self, switch or post-round restart)
                       → docket default, re-read before launch, else factory builder as today
coordinator-start
+ docket_claude_model(role): next.coordinators | owner_chat | issue_chat (claude: only)
  new claude session with no --model → that model
models.md  where defaults come from
```

## Evidence

- Fake-docket tests cover:
  - all four roles;
  - a default changed between prepare and start;
  - no second filtering;
  - null, an unknown command, a nonzero exit, bad JSON and another version, which all fall back to today's behaviour;
  - pins, complex slices, round policies, adopting from `--self`, and restarting after a failed start.
- Live read-only check: version 1, builds `openai-codex/gpt-6.2-sol`, coordinators and owner chat `claude:claude-opus-5-5`, issue chat `claude:claude-sonnet-5-5`.
- All eight repo gates pass (`builds/sk-04s.15/gates.json`).

## Merge Danger

**Door:** two-way. Any doubt falls back to today's default.

**Blast Radius:** every unpinned build launch and every new coordinator or chat on this machine. The owner's choices on docket's page now take effect. Running sessions keep their model. A slow docket falls back within 8 s (launch) or 4 s (coordinator-start).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
