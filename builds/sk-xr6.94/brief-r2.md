# Brief: sk-xr6.94

## This build
- Ticket: sk-xr6.94
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.94-claude-fallback on feat/sk-xr6.94-claude-fallback
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.94-claude-fallback
- Base: 4b67e32cb50d101476d0ee8a0355a6c993f5305a
- Report: ~/dev/utils/skills/builds/sk-xr6.94/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
When a build running in Claude Code hits its own usage limit, `launch.py fallback <ticket>` records the limit, marks the `claude:` model limited, and names the next free model, the way it already does for agy. Today `fallback` has no action for Herdr app `claude-code`, so such a build stops with "inspect stopped build" (gap found in sk-xr6.92's review).


## This round
**Review finding (Important, Spec/Risk): don't widen the shared `LIMIT` pattern.**

`model_fallback.LIMIT` now also matches `CLAUDE_LIMIT`, which changes how Pi and agy errors are read. The brief leaves Pi and agy fallback alone. Widening it could mark a Pi or agy model limited on a line that only quotes Claude Code wording.

- Restore `LIMIT` to its base pattern.
- In `claude_refusal`, test the native error with `CLAUDE_LIMIT` or `LIMIT` explicitly, so the Claude Code path keeps working.
- Add a unit test: a Pi `refusal` body whose last error line says "You've hit your session limit" is **not** treated as a limit, matching base behaviour.


## Read first
- `docket show sk-xr6.94` in the main checkout; `builds/sk-xr6.92/review.md` there.
- `AGENTS.md` in the worktree.
- `launch.py` → the `fallback` command: `guard()`, the agy `mark` action and what it records (`Usage limit`, `Fallback attempt`, `fallback.update`, the message naming the next model).
- `model_fallback.py`: `refusal`, `update`, `choose`, `CREDIT`, and how `test_model_fallback.py` builds its screens. `CREDIT_SCREEN` there was read from Pi's installed bundle rather than triggered.
- The installed Claude Code bundle (`readlink -f "$(command -v claude)"` and its package): find the exact text Claude Code shows on a usage or rate limit, and any status Herdr's `claude-code` integration reports for it (`hc get <address> --json` → `status`).
- `claude_command` and the `claude` branches added by sk-xr6.92.


## Tickets
sk-xr6.94

## Skills
- Use `tdd` at the `launch.py fallback` CLI seam with a stubbed `hc get`/`hc read`, plus `model_fallback.refusal` as a unit seam.
- First test red: a live Claude Code build terminal in `error` with the bundle's limit text → `fallback` records `Usage limit` and marks `claude:<model>` limited.


## Decisions already made
- Take the limit text from the installed bundle, quoted with its source path in a test comment. Don't trigger a real limit.
- Like agy, a running Claude Code build can't switch harness in place: record the limit, mark it, and say which model new launches will use and that the coordinator restarts the build. Don't type `/model` into a Claude Code session.
- A screen that doesn't match the known text is not a limit: keep "inspect stopped build".


## Scope and boundaries
- **Allowed:** `skills/dispatch/scripts/launch.py` (`fallback` only), `model_fallback.py` (`refusal` and patterns), their tests, `skills/dispatch/models.md`.
- **Off limits:** start and resume code, `factory/factory.yaml`, the foreman and docket repos.
- **Sibling work:** sk-xr6.93 is building a Codex harness in `launch.py`'s start/resume code and `model_fallback.py` (`parse`, `catalog`); keep out of those functions. sk-xki is building in `loop_record.py`.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp`, one full suite at a time, focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- `test_model_fallback`, `test_launch -k fallback -k claude -k agy` and `test_claude_harness` pass.
- The same eight gates pass at the final head, recorded with `closeout.py gate sk-xr6.94` from the main checkout in its own Herdr terminal with `TMPDIR=/var/tmp`.
- After the final commit, record the listed gates for the paths you touched: `(cd "~/dev/utils/skills" && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.94 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.94-claude-fallback. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
