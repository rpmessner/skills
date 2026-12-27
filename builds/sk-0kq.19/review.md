# Review: sk-0kq.19 at 809cfab0 (base 0f939785)

## Spec
- A real Git conflict (unmerged index entries) raises `TipMergeConflict`, a subclass of `TipMergeFailure`. `tip_merge_round` sends `round --merge-conflict` for it. A gate failure after a clean merge still sends a plain round, step-up included. This matches the coordinator's scope answer.
- `launch.py start` skips automatic round-model selection (step-up and stuck review) for a conflict round. The round still counts in `Fix rounds` and asks for `fix_round`. Skipping stuck review too is right, because a conflict says nothing about review progress.
- `--merge-conflict` can't be combined with `--model` and requires `--from`. The rerun hint keeps the flag.
- models.md gets one sentence.

## Standards
- No findings. The typed exception replaces text matching, as asked. The change is local to the round-model decision, so it carries over to sk-ax0.12's harness move.

## Risk
- No `factory_step` or stage-log changes. Slot jobs are unchanged apart from a conflict round asking for `fix_round`, not `step_up`. Tests cover a real trial conflict, a gate failure after a clean merge, a waiting grant, the stuck threshold, and ordinary step-up and stuck review.

Verdict: pass. Small.
