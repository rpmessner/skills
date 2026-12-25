# Brief: sk-gmv.1

## This build
- Ticket: sk-gmv.1
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-gmv.1-script-rule on docs/sk-gmv.1-script-rule
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-gmv.1-script-rule
- Base: 576e02359d4366f193b2035b46db683c465afcb3
- Report: ~/dev/utils/skills/builds/sk-gmv.1/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
One stated rule: agents write prose by default, and a new committed script, or a new check inside one, needs one of four reasons: an irreversible action, state shared between agents, strict validation, or heavy parsing (sk-gmv.1). State it once and point to it from the other places that currently push toward scripts.


## Read first
- `docket show sk-gmv.1` in the main checkout (Touches lists every place to change), and its parent sk-gmv.
- `AGENTS.md`, the `writing-for-agents` skill (follow it for every edit).
- `skills/principles/SKILL.md`, `skills/principles/references/build-the-lever.md`, `skills/principles/references/encode-lessons-in-structure.md`, `skills/lessons/SKILL.md`, `skills/writing-for-agents/SKILL.md` and its references on bundled scripts.


## Tickets
sk-gmv.1

## Skills
- Prose only, so no TDD. Use `writing-for-agents` for the edits and its behaviour check for the trial.


## Decisions already made
- **Where the rule lives:** put it in one place, the principle that owns the "build a script?" question (`build-the-lever.md` is the natural home; say if another fits better). Every other place gets a one-line pointer, not a restatement.
- **Wording to change:** "Default to building the lever", "Applying this principle produces a file", "Pick the strongest mechanism", the `lessons` step-3 default of a check and its refusal of "too much work" as a reason for prose. They must agree with the new rule.
- **Out of the rule:** throwaway scratchpad scripts, tests, hooks and existing scripts.
- **No enforcement script.** The rule is prose by design.
- **Trial:** run three past cases with a fresh agent session (`hc run` a Claude Code Haiku session in a scratch directory; give it only the changed files and the case): pinned merge approval (expect: script), a style correction (expect: prose), and a short git command sequence (expect: prose). Record each answer verbatim in the report. If a fresh session can't start, run the cases yourself and say so.
- **Always-on cost:** keep `description:` lines unchanged unless a trigger truly changes; report the `check.py` budget.


## Scope and boundaries
- **Allowed:** the files in the ticket's Touches.
- **Off limits:** any script, hook or test; `catalog.toml` unless a description changes.
- **Sibling work:** sk-gmv.2 is auditing `skills/dispatch/scripts/` at the same time and changes no files. Six publishes are queued; none touch these skills.
- **Load:** no test suites; only `check.py`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Reading the changed files together gives one answer to "should this be a script?".
- The three-case trial is recorded with the answers.
- Gates, run with `closeout.py gate sk-gmv.1 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-gmv.1 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-gmv.1-script-rule. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
