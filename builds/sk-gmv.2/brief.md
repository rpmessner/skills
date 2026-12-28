# Brief: sk-gmv.2

## This build
- Ticket: sk-gmv.2
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-gmv.2-dispatch-audit on research/sk-gmv.2-dispatch-audit
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-gmv.2-dispatch-audit
- Base: 576e02359d4366f193b2035b46db683c465afcb3
- Report: ~/dev/utils/skills/builds/sk-gmv.2/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
A short audit report: for every non-test file in `skills/dispatch/scripts/`, and the main functions of `launch.py`, `closeout.py` and `loop_record.py`, say what it protects against, whether that has happened, who calls it, and a verdict: delete, prose, keep or move (into a proper tool). The owner decides before anything is removed (sk-gmv.2). Research only: delete nothing.


## Read first
- `docket show sk-gmv.2` in the main checkout (How to check is the spec), its parent sk-gmv, and the decision question `docket question show sk-q-37b8a9b1ced9559a`.
- `AGENTS.md`; `skills/dispatch/SKILL.md` and its procedure files (`launch.md`, `closeout.md`, `models.md`, `recovery.md`, `go-queue.md`); `factory/factory.yaml`.
- `docs/specs/factory-runner.md` (the foreman runner uses these scripts per step).
- `.claude/skills/verify-factory-stage-log/` and `.claude/skills/verify-merge-approval/`.
- The `research` skill for evidence and citation format; `codebase-design` for the move-into-a-tool verdicts.


## Tickets
sk-gmv.2

## Skills
- No code. Use `research` and `codebase-design`.


## Decisions already made
- **Report:** `builds/sk-gmv.2/report.md` in the main checkout, extra tables under `builds/sk-gmv.2/evidence/`.
- **Evidence for each verdict:** a ticket id, a commit (`git log --follow`, fix commits), or a caller (`rg` across this repo, `~/dev/utils/docket`, `~/dev/utils/foreman` and `~/dev/dotfiles`, read-only). "Has it happened" means a ticket or commit shows the failure the code guards against.
- **Rule to judge by:** sk-gmv.1's draft rule, which is building in parallel: keep code only for an irreversible action, state shared between agents, strict validation or heavy parsing. Prose otherwise.
- **Always keep:** merge approval, gate checks and the hooks that enforce them (the epic leaves them alone); still list them with their reason.
- **Must include:** expected non-test line count after the cuts; the first three deletions, each small enough for one PR; the effect on the foreman runner; where surviving code should live (dispatch, docket, foreman, a package); the two verify skills and their upkeep.
- **Measure, don't estimate:** line counts with `wc -l`, fix counts from `git log`.


## Scope and boundaries
- **Allowed:** reading anything; writing `builds/sk-gmv.2/` in the main checkout.
- **Off limits:** any code change, ticket filing (list proposed tickets in the report), other repos (read-only).
- **Sibling work:** sk-gmv.1 changes the principles, lessons and writing-for-agents text at the same time. Six publishes are queued, some changing dispatch scripts (sk-xr6.95, sk-xr6.98, sk-xr6.99, sk-nrc, sk-78y): audit `origin/main` and name those in-flight changes where they matter.
- **Load:** no test suites. Light `rg`, `git log` and `wc`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Every non-test script has a verdict with evidence.
- The expected line count, the first three deletions and the foreman runner effect are stated.
- Gates, run with `closeout.py gate sk-gmv.2 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-gmv.2 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-gmv.2-dispatch-audit. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
