## Summary

Foreman's runner starts its seven agents on Claude Code, with your subscription. When a Claude Code model is limited, an agent falls back to agy, never to Codex. On 2026-12-25, during the runner's first live drive of skills, all three recovery agents failed: the API account was out of credit, and the Codex fallback was at its limit. Foreman's side is fm-0v5.32, held on this.

```diff
 factory/workers/{recovery,reviewer,briefer,answerer,follow-up}/worker.md
-  pi anthropic/claude-opus-5-5 high
+  claude claude-opus-5-5 high;   x-house.fallback: agy neon-high, carbon-high, hydrogen-high
 factory/workers/{writer,presenter}/worker.md
-  pi anthropic/claude-haiku-5-5 medium
+  claude claude-haiku-5-5 medium; x-house.fallback: agy neon-medium, carbon-medium, hydrogen-medium
 launch.py launch_worker
+  a worker with x-house.fallback uses only that list; when it runs out, refuse (never Codex)
 factory-runner.md decision 37, models.md: the new choice
```

Tickets: sk-0kq.12

## Evidence

- **Tests:**
  - each worker resolves to its `claude:` model and effort;
  - limited, it resolves to its agy model, then the next one;
  - with both limited it refuses, the message naming claude and agy, never Codex;
  - an ordinary worker's fallback is unchanged.
- **Live Claude Code start:** the real `launch.py worker writer --scratch` started `claude --model claude-haiku-5-5 --permission-mode auto --effort medium`. It read its packet and wrote the result file.
- **Live agy start:** with Haiku marked limited in a scratch state folder, the launcher picked `gemini-4-neon-medium`, which read its packet and answered.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- The runner's agents share your Claude subscription limit with your own sessions. This replaces your 2026-12-19 choice of the metered API for the reviewer.
- A Claude Code worker stops on the "trust this folder?" prompt in a folder Claude Code hasn't opened. All five current main checkouts are trusted. A newly onboarded repo has to be opened in Claude Code once before the runner uses it.
- `factory.yaml` is unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
