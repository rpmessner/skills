---
name: verify-merge-approval
description: Check the dotfiles merge guard against docket’s pinned approval record. Use before changing merge-approval.py or the JSON that docket pull show prints.
---

# Verify merge approval

`check.py` runs the real dotfiles merge guard against a fake GitHub and docket. It checks every order of up to two changes between reads and tries malformed approval records.

| Rule | Promise |
|---|---|
| `ApprovedMerge` | Whatever head an agent pins, a merge the guard lets through lands only on a head docket allowed. |
| `ExactRecord` | The guard accepts only the exact approval record for this pull request and head. It refuses missing, malformed, stale, blocked and unknown verdicts. |

Run from the repo root:

```sh
python3 .claude/skills/verify-merge-approval/check.py
python3 .claude/skills/verify-merge-approval/mutants.py
```

Use `--hook <dotfiles-worktree>/agents/claude-hooks/merge-approval.py` on both commands to check an uninstalled guard. `check.py --changes 3` extends the bound. Exit 0 means no rule breaks; exit 1 reports the shortest trace for each break. Exit 2 means the guard and fake world are out of step or the run accepted nothing. `mutants.py` removes one condition at a time in memory; it must catch every break.

## When the change is intended

- If a trace is possible in GitHub and docket, the rule break is a guard bug. Do not change the model to hide it.
- If docket or GitHub gives a different answer from the fake, compare with the real contract before changing `World.call` or `World.pull_show`. A new mutable read needs a `self.read(...)` yield point. Keep the expected records in `Checker.exact_record` in step with the contract.
- If a mutant's exact source text no longer exists, point it at the equivalent condition. Run both commands again.

The docket verdict in `World.pull_show` was last synced at `ff3339fb019f02d9e533e674e30bc3acde009d84` (`docket-cli/src/pull.rs` and `docket-core/src/pull/receipt/store.rs`). Compare changes since that commit before updating the fake. The model assumes GitHub honors `--match-head-commit` and Docket's approval receipts aren't deleted. It covers typed verdicts, carry, work-branch records, blocker reads and head changes; it does not test GitHub, docket internals, the shell walker or Pi guard wiring.
