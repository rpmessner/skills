---
id: sk-xr6.99
title: "Factory stage-log check leaves FactoryTables.tla dirty on some runs"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: sk-78y
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "PR 365 merged: mutants render tables into TLC temp folders; a killed run leaves FactoryTables.tla unchanged."
stage: "end"
---

## For you
Running the factory stage-log check leaves the checkout clean every time: `FactoryTables.tla` either matches what the check writes, or isn't committed.

## How to check
- Run `python3 .claude/skills/verify-factory-stage-log/check.py` twice on a clean main checkout and once in a build worktree: `git status --short` stays empty.
- The README or SKILL says whether the generated file is committed.

## Visual change
No

## Details
2026-12-24, reported by the sk-78y build. `.claude/skills/verify-factory-stage-log/FactoryTables.tla` is committed with a `(<<"startup fallback", "prepare">> :> <<"build">>)` row, and origin/main has it too. On some gate runs `check.py` rewrote the file from `factory.yaml` without that row, leaving the tree dirty. On a later run it didn't. The cause of the varying output isn't known: find it, likely in the input `check.py` reads or in the order it reads it, then either commit a stable file or generate it outside the tracked tree.
