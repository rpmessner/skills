## Summary

Builds tidy up before you see them. Once green, they make a simplification pass, then an API and docs pass on anything public. They also plan reviewable commits and commit as they go. Briefs and handoffs give the goal, the settled decisions, the boundaries and the done checks, and trust the agent with the rest (sk-7hj, from Mitchell Hashimoto's "Goated Prompts").

```
factory/workers/builder/worker.md
+ Commit policy: plan reviewable commits up front, commit as each increment goes green, never rewrite history
+ Build loop: simplification pass and API/docs pass before code-review, again after each fix round
+ Report: "Simplification: <what was removed>" or "Simplification: nothing to remove"
factory/workers/briefer/worker.md   → follow launch.md's fills guide (frontmatter unchanged)
code-review standards-baseline      + Simplification smells: Redundant Check, One-use Helper, Redundant Test; ticket-named tests stay
handoff                             + "Give the next agent what they need" (one home; launch.md links to it)
implement step 5                    → links to the builder's commit policy
```

## Evidence

- Ten fresh `gpt-6.2-sol` sessions (5 before, 5 after) on the same packets: a diff with a planted extra check, a one-use helper and a duplicate test, where the ticket names one test, plus a clean diff. Before and after, all of them cut the planted code, kept the named test and left the clean diff alone. Only the after sessions reported the separate pass with the exact `Simplification:` line.
- Foreman's offline checks, per foreman's coordinator: `check_factory.py` reports 0 errors, and the briefer's `timeoutSeconds` still parses as 900. Worker frontmatter, the briefer's result path and its outcome wording are unchanged, so the runner needs no update.
- All eight repo gates pass (`builds/sk-7hj/gates.json`).

## Merge Danger

**Door:** two-way. It's prose in the worker and skill files.

**Blast Radius:** every build in every repo reads the builder file. Each build gets two short extra passes and one more report line. The risk is a builder cutting a check that mattered. A check or test a ticket names is protected, and review still sees the result. It edits `factory/workers/`, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
