---
id: sk-7ky
title: "Delete Python files in pi/house-guard/ and wire Pi directly to docket guard"
type: chore
status: open
priority: 2
parent: null
blocked_by: ["docket-skc.10","docket-skc.9","dot-y89"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-31
closed: null
close_reason: null
---

## For you
Deletes all Python scripts in `pi/house-guard/` (`check-file.py`, `agy-hook.py`, `codex-hook.py`, `live.py`, `test_agy_hook.py`), trims `pi/house-guard/index.ts` to call the native Rust `docket guard` binary directly, and cleans deleted hook paths out of `factory/factory.yaml` and `AGENTS.md`.

## Why now
Owner decided on 2026-12-31 to fold the useful destructive-shell checks and no-new-Python guardrail into `docket guard` (`docket-skc.10`) and rip out all Python guard hooks (`docket-skc.9`, `dot-y89`).

## Touches
- Delete `pi/house-guard/check-file.py`, `agy-hook.py`, `codex-hook.py`, `live.py`, and `test_agy_hook.py`.
- Simplify `pi/house-guard/index.ts` (and `test.ts`) to invoke `docket guard` directly on `bash`, `edit`, and `write` tool calls with zero Python or `dotfiles` hook-dir dependency.
- `factory/factory.yaml`: remove `agents/claude-hooks/`, `agents/claude-hooks.json`, `skills/dispatch/scripts/closeout.py`, and `skills/dispatch/scripts/loop_record.py` from `protectedPaths`.
- `AGENTS.md`: update the `pi/house-guard/` bullet to reflect calling `docket guard` directly.

## Leaves alone
- All house skills under `skills/` and `catalog.toml`.
- Active `factory/workers/` definitions and `factory.yaml` blueprint stages.

## How to check
- `python3 scripts/check.py` passes with 0 errors.
- `node pi/house-guard/test.ts` passes against `docket guard`.
- `foreman check factory/` reports `Factory is valid.`
- Zero `.py` files remain under `pi/house-guard/`.

## Risk or cost
Low once `docket-skc.10`, `docket-skc.9`, and `dot-y89` land; `factory/` and `pi/house-guard/` are protected paths so this goes through PR approval.

## Visual change
No
