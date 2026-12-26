## Summary

Each new build now asks docket to save a copy of the project rules it started with, and records the answer in its build record. Nothing changes for you by itself. Once docket starts allowing merges by project settings (docket-n0r.3, then sk-04s.6), close-out will accept that only for builds with a saved copy. Saving the copies first means the rules a build started under are fixed before any merge depends on them. You chose to split this half out on 2026-12-25 (sk-q-1d6c0056e8976868).

```diff
 launch.py
+  prepare: docket settings rule-copy <ticket> --json → "- Rule copy: saved|existing settings version N <path>"
+           | "none: <reason>; every merge needs the owner's Approve" | "unavailable: <why>"   (never fails the launch)
+  prepare_round: asks again when the build has no saved copy (running builds pick one up at their next round)
 launch.md  "Rule copy" paragraph
```

Tickets: sk-04s.2

## Evidence

- **Red, then green:** six failures before the change. A fake docket covers saved, existing, none, garbage, failure and unknown command. A round fills in a missing copy, and makes no docket call when one is already saved.
- **Against docket:** `docket settings rule-copy`, shipped in docket PR 608 (`4ec87cbd`).
- **Not tried live:** the installed docket predates that command, so real builds record `unavailable` until docket is rebuilt from main.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Every build launch makes one more docket call, and a failure only adds a note.
- No merge behaviour changes: `approved` is untouched until sk-04s.6.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
