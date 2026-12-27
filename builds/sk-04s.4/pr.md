## Summary

A project set to "agent picks" lets a build choose its own design from the pictures and show you afterwards, instead of waiting for your pick. Every template stays "you pick", so nothing changes until a project opts in. The record says the agent picked, never that you approved.

```diff
 launch.py
+  Design line "Agent picked: TICKET OPTION": accepted only when `docket repo rules <ticket> --json` → answer.design_pick == "agent"
+  any doubt (no command, null answer, failure) → refused, so the owner is asked as today
 launch.md       "Agent picks" paragraph
 design-pack     says who picks
```

Tickets: sk-04s.4

## Evidence

- **Tests:** a fake docket covers: the agent picks, through `--self` and through a brief; the owner setting keeps your question; and when docket can't tell, you're asked. The record is never an owner approval. Red first, then green.
- **Docket:** `repo rules` reports `design_pick` only when design applies (docket core rule tests).
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Only the design step of builds in a project set to "agent picks". None exists yet.
- The installed docket predates `repo rules`, so such a line is refused today.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
