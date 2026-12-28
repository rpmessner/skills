## Summary

A pull request that changes only a project's declared document paths runs only that project's document checks in `gate`, `publish` and `regate`, and its receipt says so. Any other path brings back the full run (sk-6r4.2, epic sk-6r4). Research notes and ticket records stop waiting on the full test suite.

```
.agents/closeout.toml  + [document_gates] paths: tickets/ docs/ notes/ research/ builds/ *.md
                         exclude: */AGENTS.md */CLAUDE.md */SKILL.md   commands: python3 scripts/check.py
closeout.py
+ document_gate_policy(): read from the BASE commit's config (a PR can't declare itself docs-only)
+ document_gate_commands(): every changed path vs the current base is a document → document commands, else None
+ receipt: docs_only: true, gates = what ran, full_gates = the full plan (for regate and the combined queue)
  gate_record / check_gate / require_gates: a short receipt never counts as the full plan
  check_install: a config with only [document_gates] has nothing to install
```

## Evidence

- 20 focused CLI tests with local Git and the existing fakes:
  - a docs-only diff runs only document checks, and the receipt marks it;
  - one code line brings back the full run;
  - no declaration means a full run;
  - an excluded Markdown fixture forces a full run;
  - code that is only on the base doesn't count;
  - regate picks again from the new base;
  - a report claiming docs-only changes nothing.
- Red first for gate, publish reuse, the regate receipt and install.
- `verify-merge-approval` passes with eight new receipt cases. Removing the new receipt validation breaks four of them.
- No test or `scripts/check.py` reads the real repo's document folders (checked by grep).
- All eight repo gates pass (`builds/sk-6r4.2/gates.json`; this branch changes code, so it ran in full).

## Merge Danger

**Door:** two-way. Delete `[document_gates]` and every PR runs in full again.

**Blast Radius:** close-out in every repo that declares `[document_gates]`, today only this one. A path wrongly declared as a document would skip tests for a change to it. The declaration is read from main, so changing it takes its own full-run PR. Approval is unchanged. It edits `closeout.py` and `.agents/closeout.toml`, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
