# Brief: sk-0kq.12

## This build
- Ticket: sk-0kq.12
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.12-workers-claude on feat/sk-0kq.12-workers-claude
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.12-workers-claude
- Base: eb49bd1d00405173448184db14351dffc64a380a
- Report: ~/dev/utils/skills/builds/sk-0kq.12/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
The runner's seven agents run on Claude Code, and a limited Claude Code model falls back to agy, never to Codex. Ordinary builds keep their fallback (sk-0kq.12, foreman's fm-0v5.32).


## This round
Review of 21f0904 found one gap: the ticket's first check was never run live. Today's recovery agents failed at exactly that step, so stub tests aren't enough.

1. **Live Claude Code worker start.** In a scratch repo (`git init` under `/var/tmp/sk-0kq.12-probe/`, never the real checkout), start one Haiku worker (`writer`) through the real launcher path, `launch.py worker …` or whatever `launch_worker` is called from, with a minimal packet. Point its state at a scratch `XDG_STATE_HOME`. Confirm it:
   - starts on `claude` with `claude-haiku-5-5`;
   - reads the packet;
   - writes its result file.

   Quote the terminal address and the result path, then stop it. If the launcher can't run outside foreman's runner, say exactly what's missing, and run the closest real path instead: the same argv `launch_worker` builds, in a Herdr terminal labelled `scratch=1` and `ticket=sk-0kq.12`.
2. **Live agy start.** With the same scratch state (empty `limited.json`), confirm the agy command `launch_worker` would build for the medium tier starts and answers a one-line prompt, then stop it. Don't touch the real `~/.local/state/dispatch/limited.json`. If agy refuses (quota), quote the error. That's a finding, not a failure.
3. If either probe shows the argv is wrong, fix it with a test.

Not this round: `check_factory` validation of `x-house.fallback`. The coordinator files it as a follow-up.

Report as `report-r2.md`. Rerun the 8 gates only if code changed.

## Read first
- `docket show sk-0kq.12`; read-only: `cd ~/dev/utils/foreman && docket show fm-0v5.32`.
- `factory/workers/{recovery,reviewer,briefer,answerer,follow-up,writer,presenter}/worker.md` front matter (harness, model, thinking).
- `skills/dispatch/scripts/launch.py` → `launch_worker` and how it picks `complexSlice.fallback`; `skills/dispatch/scripts/model_fallback.py`; `factory/factory.yaml` → `x-house` model and fallback lists; `x-house.runnerWorkers`.
- `docs/specs/factory-runner.md` decision 37; `skills/dispatch/models.md` (Claude Code use, 70% weekly reserve; agy model names).


## Tickets
sk-0kq.12

## Skills
- `tdd` at `launch_worker`'s model choice. Red first:
  - Each of the seven workers resolves to a `claude:` model, keeping its tier: Opus stays Opus, Haiku stays Haiku.
  - With that model marked limited in a scratch `XDG_STATE_HOME`, the worker resolves to an agy model.
  - With agy limited too, the launcher refuses with a clear message and never picks `openai-codex/...`.
  - An ordinary build's fallback is unchanged.
- Map claude tiers to the current ids in `models.md` (`claude:claude-opus-5-6`/`claude:claude-opus-5-5`, `claude:claude-haiku-5-5`). Keep each worker's reasoning level where the claude harness supports it, and say what you did if it doesn't.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Runner workers use Claude Code; the fallback is agy only. Builders and ordinary builds are unchanged.
- Don't clear the agy marks in the real `limited.json`. Report whether a live agy start works, using a scratch probe only if it's cheap and read-only.


## Scope and boundaries
- **Allowed:** the seven `worker.md` files, `launch.py` (`launch_worker` and its fallback choice), `model_fallback.py` if the fallback list needs a worker scope, `factory.yaml` `x-house` model/fallback keys only if unavoidable (say so: it pauses foreman's runner), `factory-runner.md` decision 37, `models.md`, and matching tests.
- **Off limits:** foreman's repo; the builder's defaults.
- **Sibling work:**
  - sk-xr6.106 adds a factory row for an approved merge with stale gates (`factory.yaml` rows, stage-log check).
  - sk-gmv.4 trims `worktree_sweep.py`.
  - Open PRs: 376 (`protectedPaths`), 377 (`closeout.py` captures), 371.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The red/green tests above pass. The report names each worker's old and new model, and says whether `factory.yaml` changed.
- Gates, run with `closeout.py gate sk-0kq.12 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.12 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.12-workers-claude. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
