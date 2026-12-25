## Summary

The runner spec records your Q4 answer: the read-only runner pieces `tally`, `validate_result.py` and `repo_factory.py` may move into foreman. Every other dispatch script stays the one implementation in skills. The accepted dispatch audit recommended this move, and you chose it on 2026-12-25 (sk-q-a64a6cf1c1e68bb4).

```diff
 docs/specs/factory-runner.md, Non-goals
-- Porting the dispatch scripts to Elixir. The scripts stay the one implementation of each step (Q4).
+- ... (Q4), except read-only pieces: tally, validate_result.py and repo_factory.py may move into foreman
+  (owner, sk-q-a64a6cf1c1e68bb4, 2026-12-25).
```

Tickets: sk-gmv.6

## Evidence

- **Gate:** `python3 scripts/check.py` passes.

## Merge Danger

**Door:** two-way

**Blast Radius:** spec text only. The moves themselves are later tickets.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
