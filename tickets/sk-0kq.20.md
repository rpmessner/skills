---
id: sk-0kq.20
title: "A Pi --model that pi doesn't list is refused before a build starts"
type: bug
status: closed
priority: 3
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch fix/sk-0kq.20-pi-model-check at b6433ae9f18c and worktree ~/dev/utils/skills-worktrees/sk-0kq.20-pi-model-check kept."
stage: "review"
---

## For you
A mistyped Pi model, such as `openai-codex/gpt-6.2-luna`, is refused at launch with the listed names, instead of failing at the build's first turn.

## Why now
Owner instruction 022f92ff7b4c (2026-12-27, on sk-0kq.18): docket-nwi.69 launched with `openai-codex/gpt-6.2-luna`, which doesn't exist (the listed name is `gpt-6-luna`), and failed at its first turn. `launch.py` `check_provider` checks only that pi lists the provider. The codex and agy branches already check the model name.

## Touches
- `launch.py` `check_provider`, Pi branch: require `provider model` in `pi --list-models <provider>`. On a miss, name the closest listed models. Keep the existing skip with a warning when pi can't be run.
- Tests.

## Leaves alone
- Unqualified Pi names.
- The codex and agy checks.
- Fallback.

## How to check
`go --model openai-codex/gpt-6.2-luna` refuses before preparing and names `gpt-6-luna`. `--model openai-codex/gpt-6-luna` starts. pi failing to run warns and goes on.

## Risk or cost
Low. Every Pi launch already runs `pi --list-models`.

## Visual change
No

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: fix/sk-0kq.20-pi-model-check b6433ae9f18c, reviewed and passed, not published. Worktree and branch kept.
