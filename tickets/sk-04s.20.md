---
id: sk-04s.20
title: "Dispatch reads the board queue instead of Go"
type: chore
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-uba.5"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-29
closed: 2026-12-29
close_reason: "Merged in PR 434: coordinator-start, orient, tickets and the dispatch chat pages read the board queue and capacity in switched projects, and keep Go in unswitched ones. Full checks passed at 971a235d (gate recorded). README: nothing changed for a reader."
provenance: {"raised_by":"t109m","source_kind":"inbox_message","source_ref":"docket-uba.5","raised_at":"2026-12-29T21:30:00Z"}
---

## For you
When docket switches skills to the board, the coordinator and owner chat keep working: they read the board queue from `docket ready` and admission from `docket capacity`, not `docket ready --go`.

## Why now
docket-uba.5 removes Go from projects that switch to the board. Skills still reads `docket ready --go` at coordinator start and in orient, so a switch would leave the coordinator reading an empty or failing queue. Nothing switches until the owner says so after uba.5 merges. The docket coordinator (t109m) will send the exact command changes when uba.5's PR is up.

## Touches
- `skills/dispatch/scripts/coordinator-start`: the start and restart prompts (lines 20, 45, and the `--scope` rewrite at 383) and `test_coordinator_start.py`.
- `skills/orient/SKILL.md`: the Go queue read in step 3.
- Go wording in `skills/dispatch/chat.md`, `global.md`, `issue-chat.md` and the `tickets` skill description, only where the board changes what it means.

## Leaves alone
- docket itself. Other repos' coordinators.
- Owner-only actions: only the owner switches projects.

## How to check
Nothing in skills reads `docket ready --go` or mentions Go where the board replaces it. A coordinator started with `coordinator-start` on the new docket reads `docket ready` and `docket capacity` and finds the board queue. `scripts/check.py` and the dispatch script tests pass.

## Risk or cost
Small, but timing matters: merge it only once uba.5 has merged, and before docket switches skills to the board. Changing it too early breaks reads on the current docket.

## Visual change
No

## Notes
- 2026-12-29 user: From the docket coordinator (t109m), with docket-uba.5 up as docket PR 705: (1) to find what may start, read docket capacity --json instead of docket ready --go --json; grants are in .granted[], redeemed with docket slot redeem. (2) For the board queue, read plain docket ready --json, which lists cards saved in Ready. In a switched project docket refuses Go, pause, hold and First, so drop docket go, docket hold and pause steps there; waits become board moves, though hold and release still work as coordinator wait reports. Unswitched projects keep the old commands, so the wording has to work for both until every repo switches. Runbook: docs/coordinator.md on that branch.
- 2026-12-29 user: Correction from t109m: in a switched project, docket refuses hold and release too. Coordinator waits use docket column wait <id> and docket column clear <id>. See 'Switch a project to the board' in docs/coordinator.md on docket PR 705.
