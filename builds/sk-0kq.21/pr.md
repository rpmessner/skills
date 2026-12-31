## Summary

Switch the `foreman` and `reviewer` factory workers from Claude Code to Pi (`openai-codex/gpt-6.2-sol`), matching `builder` so all ticket-run workers default to Pi and Claude stays a backup.

```diff
 factory/workers/foreman/worker.md
   harness:
-    type: claude-code
+    type: pi
+    model: openai-codex/gpt-6.2-sol

 factory/workers/reviewer/worker.md
   harness:
-    type: claude
-    model: claude-sonnet-5-6
-    reasoningLevel: high
+    type: pi
+    model: openai-codex/gpt-6.2-sol
```

Tickets: sk-0kq.21

## Evidence

No live ticket launch was exercised; verification is schema + gate load against the edited `factory/` directory.

- **Before:** `foreman` declared `claude-code` and `reviewer` declared `claude` (`claude-sonnet-5-6`), overriding Foreman's built-in Pi default on every ticket run.
- **After:**
  - `python3 scripts/check.py` → `63 skills, always-on 14180 chars = ~3545/4200 tokens (old measure 2102), 0 errors`
  - `Foreman.FactorySpec.load/1` → `{:ok, factory}` with:
    - `builder`: `type: pi`, `model: openai-codex/gpt-6.2-sol`
    - `foreman`: `type: pi`, `model: openai-codex/gpt-6.2-sol`
    - `reviewer`: `type: pi`, `model: openai-codex/gpt-6.2-sol`

## Merge Danger

**Door:** two-way

Reverting the two worker frontmatter blocks restores Claude immediately.

**Blast Radius:** Low

Affects only newly launched Foreman ticket runs after merge (and once Foreman reloads the factory). Running sessions keep their current harness.
