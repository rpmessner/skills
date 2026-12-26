---
id: sk-0kq.16
title: "Complex builds and stuck reviews run in Claude Code on Max, with a 70% weekly reserve"
type: feature
status: open
priority: 2
parent: sk-0kq
blocked_by: ["sk-0kq.14"]
related: []
supersedes: []
discovered_from: sk-0kq.4
labels: []
created: 2026-12-25
closed: null
close_reason: null
---

## For you
Complex builds run on Opus, and stuck reviews on Fable, in Claude Code on your Max subscription instead of paid API credit. Builds stop using Max once 70% of its weekly window is used, so your chats and coordinators keep the rest.

## Why now
You accepted this on December 24 (sk-q-2660861815867eea, points 3 and 6), but nothing was filed to build it. Both rules still go through Pi on the Anthropic API, which is out of credit. Claude Code is already in the build fallback list, and no code in `launch.py` or `model_fallback.py` checks a reserve.

## Touches
- `x-house.models` in `factory/factory.yaml`: `complexSlice` becomes Claude Code Opus 5.5 with Astra still as its backup, `stuckReview` becomes Claude Code Fable 5.2, and the 70% reserve is stored as a setting.
- `skills/dispatch/scripts/model_fallback.py`, which today refuses any `stuckReview` harness except Pi, and the round code in `launch.py` that picks Fable from Pi's model list.
- Before a build starts, resumes or begins a fix round on Claude Code, read the weekly window's used percentage and skip Claude Code at 70% or more. `omarchy-agent-usage-claude --limits-only` already returns percentages and reset times (sk-0kq.1).
- `scripts/check_factory.py`, the factory schema if needed, `skills/dispatch/models.md` and tests.

## Leaves alone
- Coordinators, owner chats and issue chats, which may use all of Max.
- A Claude Code build already in the middle of a turn: it is not stopped at 70%.
- The order of the ordinary fallback list (separate ticket).
- The step from Sol to Astra at fix round 2.

## How to check
- `python3 skills/dispatch/scripts/launch.py model show` prints Claude Code Opus for complex slices, Claude Code Fable for stuck reviews and the 70% reserve.
- With a fake usage reading of 69%, a `--complex` build starts on Claude Code Opus. At 70% it starts on Astra and says why.
- A build with three unclean fix rounds gets its next round on Claude Code Fable. When it was running on another harness, its worktree and commits are kept.
- When usage can't be read, the launcher says so and does not use Claude Code for that build.
- `python3 scripts/check.py` and the dispatch tests pass.

## Risk or cost
Medium. Complex builds will use Max faster. A stuck review now changes harness, so it starts a new session instead of switching the model in place. Changing `factory.yaml` pauses foreman's runner until its pin is updated: tell the foreman coordinator when this merges.

## Visual change
No
