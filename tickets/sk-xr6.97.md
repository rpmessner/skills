---
id: sk-xr6.97
title: "launch.py round takes --model, and a stale step_up grant doesn't block a fix round"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "Merged in PR 360 at ff0b5170; approved at 8e86a63"
stage: "end"
---

## For you
A coordinator can start the next fix round of a reported build on a chosen model and harness, such as `claude:claude-sonnet-5-5`, with `launch.py round <ticket> --model <spec> --from <file>`. A stale `step_up` slot grant no longer blocks a round that ends up not stepping up.

## Why now
2026-12-24, docket-ys4 (docket coordinator t5cg). The owner's instruction 1a9b25157833 was "relaunch fix round 6 in Claude Code, don't wait for Sol". There was no supported way to do it:
- `launch.py round docket-ys4 --from <file>` printed "stuck-review target anthropic/claude-fable-5-2 is limited; round stays on openai-codex/gpt-6.2-sol" (Sol's mark had expired), then refused with "slot granted to step_up, not fix_round; run docket slot ask docket-ys4 fix_round".
- `docket slot ask docket-ys4 fix_round` refused with "already has a slot granted for model step-up". Docket reissues the `step_up` grant about every 10 minutes, so it never clears.
- `launch.py restart docket-ys4 --model claude:claude-sonnet-5-5` refused with "existing report: builds/docket-ys4/report-r5.md". Restart is only for untouched builds; this one has 9 commits and a round-5 report, and its Pi terminal is gone.
- `round` has no `--model`. Its stuck-review branch only picks the first unlimited fallback, so a coordinator can't follow an owner's choice of model.

## Touches
- `skills/dispatch/scripts/launch.py`:
  - **`round --model <spec>`:** validated like `restart --model`. It switches the round's model, opening a new session on a harness change, as the stuck-review switch does.
  - **Grant job:** when the job a round computes is `fix_round` but the ticket's live grant is `step_up` (asked when a step was expected, and the target is now limited), redeem that grant for the round instead of refusing. Log what happened.
- `models.md`: the `round --model` line.
- Tests: `test_launch.py` at the CLI seam.

## Leaves alone
- Docket's slot jobs.
- `restart`'s untouched-build rule.
- `factory/factory.yaml` model settings.
- The stuck-review and step-up rules when no `--model` is given.

## How to check
- In tests, a reported build whose terminal is gone, with `round --model claude:claude-sonnet-5-5`, starts a Claude Code session in its worktree and sends the round.
- A round whose step-up target is limited proceeds on a live `step_up` grant.
- Without `--model`, the selection is unchanged.

## Risk or cost
Low. An explicit model is the coordinator's choice and is logged. Redeeming a `step_up` grant for a plain fix round uses the same one slot.

## Visual change
No
