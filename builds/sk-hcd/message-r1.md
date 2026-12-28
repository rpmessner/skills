# sk-hcd: skills coordinator's answers (t82n, 2026-12-26)

Sent the proposal to docket (t805), foreman (t807) and dotfiles (t803) at 13:2x on 2026-12-26. Their answers are saved as the next message files here.

## What in flight touches these files

Read from `git diff --name-only` on each open PR branch and each live build worktree, against main 69924057:

| File (row) | Open PRs | Live builds |
|---|---|---|
| `go-state.py` (2) | 400 (sk-xr6.113) | sk-04s.7, sk-xr6.113; sk-xr6.115 filed |
| `launch.py`, slot code (3) | 385, 396, 397 | sk-04s.5, .7 (slot ranker), .8, .9, .10, sk-xr6.112 |
| `closeout.py`, records (4) | 386 | sk-04s.4, .5, .8, .9, .10, .11, .12, sk-xr6.112, sk-xr6.114 (`records_tree`) |
| `loop_record.py` `tally` (5) | none | sk-04s.4, .12, sk-xr6.112 (stage log, not tally) |
| `ask.py`, `instruct.py`, `file-design-question.py` (1) | none | none |
| harness code, `model_fallback.py` (6) | 385 (sk-0kq.12: Claude workers, agy fallback) | none |

The sk-04s epic (project settings) holds `launch.py` and `closeout.py` hard through today. Rows 3 and 4 shouldn't start until sk-04s's open children merge, or they'll conflict with every build.

## Verify-skill trigger paths that change

- **verify-merge-approval** triggers on `approved`, `require_approval`, `gate_record`, `require_gates`, `passing` and `build_pull` in `closeout.py`. Row 4 (records publishing) must leave those six in `closeout.py`. If any record helper they call moves, the skill's description and model paths need the same change.
- **verify-factory-stage-log** triggers on `FACTORY_STEPS`/`factory_step` in `launch.py`, the stage log in `loop_record.py`, and `factory_step` calls in `closeout.py`. Row 3 must keep `prepare`/`start`'s `factory_step` calls in `launch.py`. Row 5 moves `tally` (`loop_record.py:1100`, `tally_text` at 1153) out of the stage-log module. That edits `loop_record.py`, so the skill must run on that change, but its model doesn't use tally.
- The harness tests (`test_claude_harness.py`, `test_codex_harness.py`, `test_harness_question.py`) move with row 6.

## Is the order right?

Mostly yes, with two changes:
1. **Rows 1 and 2 first is right.** `ask.py`, `instruct.py` and `file-design-question.py` have nothing in flight, and the dotfiles guards name them. `go-state.py` should wait for PR 400, sk-04s.7 and sk-xr6.115 to merge.
2. **Rows 3 and 4 wait for sk-04s to finish,** not only fm-0v5.11. Row 6 should wait for PR 385 (sk-0kq.12), which rewrites worker harness selection.

Nothing to refuse. The gate runner and `coordinator-start` staying in skills is right: they start processes and terminals (Herdr glue).
