# Brief: sk-0kq.14

## This build
- Ticket: sk-0kq.14
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.14-codex-sol on feat/sk-0kq.14-codex-sol
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.14-codex-sol
- Base: fc07f3386ca5844b946670ff16f89ce6cf73ff5b
- Report: ~/dev/utils/skills/builds/sk-0kq.14/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
New builds start on Pi `openai-codex/gpt-6.2-sol`. The automatic fallback list adds the Codex CLI and agy entries in the owner's order, so nobody picks them by hand (sk-0kq.14, the owner's answer to sk-q-2660861815867eea).


## This round
Review passed. One addition from the owner's instruction 3f31bba81f50 (in `docket show sk-0kq.14`), which asks for the top-tier rule in models.md in this ticket:
- Add a short paragraph to `skills/dispatch/models.md`: builds use mid-tier or cheaper models (Sol for normal work, Luna for mechanical chores, or a Google model below its top tier). Top-tier models (Astra, Opus, Fable, or the top Google model) only when a build truly needs one, for example the same problem coming back after fix rounds on a lower tier, and the coordinator logs the reason. This covers `--complex` and the automatic Sol→Astra step at fix round 2: when round 2 isn't for the same problem, the coordinator keeps the build on Sol with `round --model`. Claude Code stays the fallback when these are limited, and builds never wait for a limit.
- Check that no entry you put in the fallback list is a top tier. Find out from the providers' own listings (`pi --list-models`, `agy models`) which Google model is the top tier. If `gemini-4-neon` is the top Google tier, use the tier below it instead, both in Pi and agy, update KNOWN models only if they're in your files, and say so in the report.
- Also fix the capital "The" after a semicolon in the builder-default sentence.
Commit, rerun all eight gates with `closeout.py gate` at the new tip, and update the report.

## Read first
- `docket show sk-0kq.14`: the order and the How to check.
- What sk-0kq.12 (PR 385, merged at fc07f338) changed: `~/dev/utils/skills/builds/sk-0kq.12/pr.md`. It moved the runner workers to Claude Code with agy fallback and edits the same launch.py and models.md areas.
- `factory/factory.yaml` → `x-house.models` (a foreman protected path), `factory/workers/builder/worker.md`, `skills/dispatch/scripts/model_fallback.py`, `launch.py` (`model show`, host checks for agy and Codex), `skills/dispatch/models.md`.


## Tickets
sk-0kq.14

## Skills
- `tdd`:
  - `launch.py model show` prints Pi Codex Sol as the default and the fallback list in the ticket's order;
  - in a scratch state folder (`XDG_STATE_HOME` in a temp dir), marking each entry limited in turn makes the next launch pick the following one, across Pi, agy, the Codex CLI and Claude Code;
  - every model named is listed by its own harness (use the existing harness tests' fakes).
- Load `verify-factory-stage-log` if anything beyond `x-house.models` in factory.yaml changes.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Order: Codex CLI `gpt-6.2-sol`, agy Gemini, agy's Claude and GPT pool, Pi `google-ai-ultra`, Claude Code Sonnet 5.5, then Pi Anthropic Haiku and Sonnet.
- Never touch the real `~/.local/state/dispatch/limited.json`; tests use a scratch state folder.
- Leave alone: complex slices, stuck reviews, the Claude Max reserve, the Sol→Astra step at fix round 2, runner agents, coordinators and chats, and API cap tracking.
- The "first real Codex CLI build" check (owner-record edit blocked, ordinary edit allowed) can't be run inside this build. Report it as the remaining live check.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml` (`x-house.models` only), `factory/workers/builder/worker.md`, `model_fallback.py`, `launch.py` (model selection and host checks), `models.md`, their tests.
- **Off limits:** docket, foreman, dotfiles, `~/.local/state`.
- **Sibling work running now:**
  - sk-04s.8 and sk-04s.9 change `factory.yaml`'s x-runner rows (a different section) and are waiting to publish.
  - sk-04s.5, .7, .10 and .12 touch `launch.py`'s prepare, start and slot code.
  - sk-ax0.12 (harness package) may start soon and will move harness code you edit. Keep your changes to the model list and selection.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The ticket's How to check passes, except the live Codex CLI edit check, which is reported.
- Gates, run with `closeout.py gate sk-0kq.14 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.14 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.14 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.14-codex-sol. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
