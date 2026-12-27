---
id: sk-0kq.19
title: "A conflict round from a tip merge doesn't move a build up to a top-tier model"
type: bug
status: closed
priority: 2
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 404: a tip-merge conflict round keeps the build's model"
stage: "end"
---

## For you
A build sent back only for a merge conflict at publish stays on its model. It doesn't move to the top tier.

## Why now
docket's coordinator (t805) hit it on docket-n0r.15: the conflict round was fix round 2, so the step-up moved a one-file merge conflict to Astra. Owner rules 3f31bba81f50 and e7903137f4f1 allow the top tier only with a logged reason, and round 2 stays on Sol unless it's the same problem.

## Touches
- `closeout.py` `tip_merge_round` (calls `launch.py round` with no `--model`).
- Possibly the step-up condition in `launch.py` `round` (`step_up = resuming and model is None and ... Fix rounds >= step_at`).
- Choose one: pass the recorded model, or mark a tip-merge round so it doesn't count toward the step-up.

## Leaves alone
- The step-up for real review findings.
- Stuck-review handling.

## How to check
A fake build on the step_from model with Fix rounds at step_at - 1 gets a tip-merge conflict. The round stays on the recorded model and logs no step-up. A review round at the same count still steps up.

## Risk or cost
Low. closeout.py is protected under the owner's pause plan (b93cab516d7c), so this waits in Backlog until the foreman runner update. Run verify-factory-stage-log if the round's stage events change.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Deferred by request
