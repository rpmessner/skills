---
id: sk-xr6.120
title: "A failed regate on an approved pull request can go back to its build"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch fix/sk-xr6.120-regate-round at 8654875a2184 and worktree ~/dev/utils/skills-worktrees/sk-xr6.120-regate-round kept."
stage: "review"
---

## For you
When an approved pull request's regate fails on a clean GitHub merge (main changed underneath it), the coordinator can send it back to the build as a fix round, instead of only fixing it by hand.

## Why now
docket's coordinator (t805) hit it on 2026-12-27. docket #631 (docket-n0r.6) was approved and GitHub showed CLEAN, but regate's trial merge failed to compile: main gained Edit::Install from #629 and the branch's match had no arm for it. Every route back refused:
- `launch.py round` says "inspect docket stalled (in_review)" (`launch.py` round pickup check);
- `closeout.py tip-merge` says "cannot confirm a conflict or failing checks (GitHub merge state: CLEAN)" (`check_tip_merge_need`).

The only path left is the coordinator fixing it by hand and republishing. More parallel merges make this common.

## Touches
- `launch.py` round: accept `in_review` when the build's latest regate failed and its receipt was removed. Name the regate log as the cause.
- Or `closeout.py` regate: on a failed trial with a live build terminal, send the round itself, as `tip_merge_round` does.
- `skills/dispatch/closeout.md`: the failed-regate step.

## Leaves alone
- Regate's trial merge and gates.
- The rule that a changed head needs a fresh Approve.

## How to check
A fake approved PR whose regate fails a gate on a clean merge → a fix round reaches the build with the regate log as findings, and the PR keeps waiting. A passing regate changes nothing. A round on an in-review PR with a good receipt is still refused.

## Risk or cost
Medium: the review and merge path. Run verify-merge-approval and verify-factory-stage-log.

## Visual change
No

## Notes
- 2026-12-27 user: Related, seen 2026-12-27 on PR 407: after a failed regate removed gates.json, closeout.py tip-merge refused ('missing gates; run closeout.py regate'), and the regate itself fails on the conflict. That's a loop. Once docket sent the PR back, 'launch.py round <t> --sent-back --merge-conflict --from <file>' worked. A follow-up may let tip-merge use the PR's last gate list when the receipt was removed by a failed regate (closeout.py, protected).
