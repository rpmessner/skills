# Brief: sk-78y

## This build
- Ticket: sk-78y
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-78y-fork-ports on feat/sk-78y-fork-ports
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-78y-fork-ports
- Base: ed2d5639328d6147f52ae8ffe5bf777f3611db92
- Report: ~/dev/utils/skills/builds/sk-78y/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Port the useful changes from the user's work fork of this repo onto current main by hand, without anything work-specific (sk-78y). The fork's main is fetched here as `refs/remotes/work/main` (`6f2a5cbc`). It split from this repo on 2026-12-16 and is far behind: never merge or cherry-pick it whole. Read each commit with `git show <sha>` and port the logic.


## Read first
- `docket show sk-78y` in the main checkout: the take list, the do-not-take list, and How to check.
- `AGENTS.md` and `catalog.toml` in the worktree.
- For each commit to take, `git show <sha>` (the object store is shared with the main checkout):
  - **Build cost:**
    - `f5933509`: Claude Code builds start with `--autocompact 150000`. Here that is `claude_command` in `skills/dispatch/scripts/launch.py`, added by sk-xr6.92.
    - `688ca99f`, **brief template part only**: batch independent reads and checks, start from named line ranges, send long output to a file.
  - **Tools:**
    - `2e677344`, `3843b63e`, `89eb09ef`: design-pack checks each Mermaid block in a real browser, and picks a Playwright version whose browser is installed.
    - `bc70a6f7`, `ff2acba2`, `b33c8126`: walkthroughs record at a chosen size and can press keys.
    - `b7776eee`: coordinator-start turns a repo name into a valid terminal name.
    - `dbaec518`: publish waits for GitHub to show the pushed head.


## Tickets
sk-78y

## Skills
- Use `tdd` per change: port each commit's fork test, adapted, and see it fail without the change. For `f5933509` the seam is `test_launch.py` / `test_claude_harness.py` (the start, resume and worker commands include `--autocompact 150000`).
- Use `writing-for-agents` for the brief-template text.
- One commit per ported change, naming the fork commit it came from in the body.


## Decisions already made
- **Not in this build:** `f9c73787` (drop five skills) and `9be3f54d` (binding state machines). The owner decides those in question sk-q-ebf8807bcaa8b34c, and they'll come as a later round if taken.
- **Do not take:**
  - the fork's model choices (Sonnet start, ask before paid models);
  - `7afafe70` (private path check);
  - `5e80bd66` (interview cards);
  - linked-repo and work-branch rules;
  - any reference to work projects.
- **Privacy:** no work project, employer, organisation, internal URL or work path may appear in the diff, commit messages or report. If a ported change only makes sense with work context, leave it out and say so in the report.
- **No new tool installs** in this build. If the Mermaid check needs `mmdc` or a Playwright browser that isn't installed, port the code with a clear "not installed" message and a test for that path, and report what is missing on this machine.


## Scope and boundaries
- **Allowed:**
  - the skills these commits touch: dispatch's `launch.py` (the Claude command only), the brief template, `coordinator-start`, and `closeout.py` (the publish wait only);
  - `design-pack` and `walkthrough`;
  - their tests;
  - `catalog.toml` only if a skill's provenance changes.
- **Off limits:** `factory/factory.yaml` model settings, other dispatch behaviour, the fork itself, and anything in the do-not-take list.
- **Sibling work:** PR 358 (sk-xr6.94, Claude Code fallback in `launch.py`) and PR 359 (sk-xr6.95, `closeout.py approved`) are approved and merging. Keep `launch.py` and `closeout.py` changes small and local.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp` and `--gate-timeout 5400`, one full suite at a time; focused tests with `nice -n 19`.


## Browser checks
None required. If the Mermaid check can run here, run it once on an existing design pack and include the output.


## Design
None: nothing a user sees changes.


## Done when
- Each taken change has its adapted test, red without the change.
- A Claude Code build's start command shows `--autocompact 150000`.
- The report lists each fork commit as ported, partly ported (and why), or left out (and why).
- `git diff origin/main...HEAD` contains no work project, employer or work path (state the grep you used).
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-78y --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-78y-fork-ports. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
