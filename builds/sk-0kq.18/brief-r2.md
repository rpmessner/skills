# Brief: sk-0kq.18

## This build
- Ticket: sk-0kq.18
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.18-jev-model on feat/sk-0kq.18-jev-model
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.18-jev-model
- Base: e93f1d30d354f9765860cfe5ff0133dbc2be3411
- Report: ~/dev/utils/skills/builds/sk-0kq.18/report-r2.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A build launched without `--model` starts on the model tier Jev picked for its ticket, mapped onto the owner's GPT-first rule, instead of the same builder for every ticket (sk-0kq.18).


## This round
PR 415 was sent back: it conflicts with main at 7833390, in `skills/dispatch/models.md`, `skills/dispatch/scripts/launch.py` and `test_launch.py`. Main now has sk-04s.15 (PR 412): new builds start on docket's model defaults (`docket model-defaults show --json`, the resolved `next` model for the role), falling back to the factory builder when docket gives no usable answer. It also has sk-6r4.1 and sk-6r4.2 (closeout only). sk-0kq.14 (factory fallback list and builder Sol) is being fixed in parallel and is not on main yet.

Merge `origin/main` into your branch and resolve it so the order is:
1. explicit `--model`, then `--complex`;
2. a docket per-ticket model override;
3. Jev's confident pick (>= 0.55), mapped to GPT;
4. docket's model default for the role;
5. the factory builder.

Keep both loop records: Jev's `Model policy`/`Model reason`, and sk-04s.15's default record. Merge both models.md paragraphs; neither replaces the other. Add a test that a confident Jev pick beats docket's default, and that no score falls to docket's default. Rerun all eight gates with `closeout.py gate` at the new head and report.

## Read first
- `docket show sk-0kq.18`, and the owner answer in `docket question show sk-q-7175432b0227cd8c`.
- docket's agent docs: `docket capacity --json` carries `scores` ({ticket: {size, model, score: {model_pick, model_confidence, jev_model, ...}}}) when Jev or an override set them. See `~/dev/utils/docket/crates/docket-cli/src/skill.txt` around "scores", and `~/dev/utils/docket/docs/specs/build-slots.md` decisions 16, 17 and 25. Run `docket capacity --json` in `~/dev/utils/docket` for a real example.
- `skills/dispatch/models.md`: the Top tier paragraph and GPT tiers. Also `launch.py` model selection (`available_model`, `go`/`prepare`, `--complex`).


## Tickets
sk-0kq.18

## Skills
- `tdd` at `launch.py go`/`prepare` with a fake `docket capacity --json`:
  - haiku → `openai-codex/gpt-6-luna`;
  - sonnet → `openai-codex/gpt-6.2-sol`;
  - opus → `openai-codex/gpt-6.3-astra`, with the reason (Jev pick, confidence, jev_model) logged in loop.md;
  - confidence below 0.55, no score, no `scores` key, docket failing or bad JSON → the factory builder (today's behaviour);
  - `--model` and `--complex` still win.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Only the starting model changes. Fallback on a limit uses the factory list as today.
- The owner's rule: GPT first, and top tier only with a logged reason. A Jev opus pick is that reason; record it.
- Skills' Jev opt-in is the owner's setting. The coordinator is asking docket how to set it, so the build doesn't touch it. With no scores, everything behaves as today.


## Scope and boundaries
- **Allowed:** `launch.py` model selection, `skills/dispatch/models.md` (one short paragraph on the mapping), tests.
- **Off limits:** `closeout.py`, `loop_record.py`, `factory/` (foreman-protected, frozen until the runner update), docket.
- **Sibling work running now:** sk-ax0.12 (reviewed, waiting to publish last) moves harness code, including `available_model`, from launch.py to `harness/runtime.py`. Keep your change small and in one function where possible so it carries over. sk-0kq.13 and sk-0kq.14 also touch launch.py and models.md.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Each mapping case is covered by a test, and launches with no scores behave exactly as on main.
- Gates, run with `closeout.py gate sk-0kq.18 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.18 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.18 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.18-jev-model. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
