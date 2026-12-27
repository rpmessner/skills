## Summary

A build sent back only because a tip merge at publish hit a Git conflict keeps its model. That round no longer triggers the Sol→Astra step-up or the stuck-review move to Fable (sk-0kq.19). It still counts as a fix round.

```
closeout.py
+ class TipMergeConflict(TipMergeFailure)   raised when the trial merge leaves unmerged index entries
  gate_tip_merge → tip_merge_round(..., merge_conflict=True) → launch.py round --merge-conflict
  gate failure after a clean merge → plain round (unchanged)
launch.py
+ round --merge-conflict (exclusive with --model, needs --from)
  start(): automatic_round_model = resuming and no --model and not merge_conflict
           step-up and stuck review only when automatic_round_model
models.md  one sentence
```

## Evidence

- Red test first: a real trial Git conflict asked docket for a `step_up` slot.
- Green, through the command line with fakes:
  - the conflict asks for `fix_round`, relaunches on Sol, counts fix round 2, switches no model and pushes nothing;
  - a gate failure after a clean merge still asks for `step_up` and moves to Astra;
  - a conflict past the stuck threshold keeps its model;
  - ordinary step-up and stuck review are unchanged.
- All eight repo gates pass (`builds/sk-0kq.19/gates.json`).

## Merge Danger

**Door:** two-way. One flag, set only for a typed conflict.

**Blast Radius:** fix rounds that `closeout.py` sends after a tip-merge conflict, in every repo that uses dispatch. Review rounds, explicit `--model` rounds and slot jobs for everything else are unchanged. Docket's coordinator reported the case (docket-n0r.15 moved to Astra over a one-file conflict).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
