# Brief: sk-k6c

## This build
- Ticket: sk-k6c
- Coordinator: Herdr terminal t2j7
- Worktree: ~/dev/utils/k6c-retire-foreman on docs/sk-k6c-retire-foreman
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): k6c-retire-foreman
- Base: 7743fb0fc7b54e3673247f5bd0f3389e5c830a4c
- Report: ~/dev/utils/skills/builds/sk-k6c/report.md
- Test-session model: anthropic/claude-haiku-5-5

## Goal
The skills repo stops routing anyone to foreman: the tickets skill's legacy section says the first work in any repo still on foreman tickets is migrating it to docket, before anything else; and the house skills, docs and scripts here no longer name foreman as a live tool.


## Read first
- `docket show sk-k6c` in the main checkout (the owner's words and standing rule).
- `skills/tickets/SKILL.md` (Ticket tool, legacy foreman section, Onboard a repo to docket).
- `rg -n -i foreman skills/ scripts/ factory/ docs/ AGENTS.md CLAUDE.md` in the worktree. `docs/specs/foreman-fork/` and `docs/specs/factory-runner*` are history or the new runner: leave them.


## Tickets
sk-k6c

## Skills
- Docs mostly. If a script still calls `foreman` (for example a ticket-tool fallback in dispatch scripts), use `tdd`: the script picks docket and never shells out to `foreman`; a repo without `docket.toml` gets the onboarding message instead.
- `writing-for-agents` for the skill text.


## Decisions already made
- Owner's standing rule (2026-12-19): "any first move for any repo using it will be to migrate it over to docket". Write it as the tickets skill's rule for a repo with `tickets/` but no `docket.toml`.
- Keep the foreman ticket verbs out of the skill entirely; point at docket's onboarding.
- `rpmessner/foreman` becomes the runner's repo (decision 39 of the runner spec). Mentions of foreman as the new runner's repo stay.


## Scope and boundaries
Allowed: `skills/tickets/`, any other `skills/*/SKILL.md` or reference file that routes to foreman, `skills/dispatch/scripts/` only where code shells out to `foreman` (with tests), `catalog.toml` only if a skill entry names foreman.

Off limits:
- Other repos: dotfiles' `agents/dev-root/AGENTS.md`, the installed binary, ui-o-matic and form-engine onboarding, and GitHub (the coordinator routed those).
- `docs/specs/foreman-fork/`, `docs/specs/factory-runner*`, `tickets/`, `builds/`.
- Running siblings: sk-mar (closeout.py), sk-lnd (dispatch refused-question path), sk-uht (factory.yaml, check_factory.py, launch.py design pick). Expect small doc merges.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- `rg -n -i foreman skills/ scripts/ AGENTS.md CLAUDE.md` finds only historical mentions or the new runner's repo; list each remaining hit and why in the report.
- Gates:
  - `python3 scripts/check.py`
  - `nice -n 19 python3 -m unittest discover -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python -m unittest discover -s skills/dispatch/scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd "~/dev/utils/skills" && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-k6c --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/k6c-retire-foreman. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
