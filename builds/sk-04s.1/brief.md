# Brief: sk-04s.1

## This build
- Ticket: sk-04s.1
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.1-protect-approval-code on fix/sk-04s.1-protect-approval-code
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.1-protect-approval-code
- Base: aa7472c5c8f5d1422103b6ae5f493cd874409d93
- Report: ~/dev/utils/skills/builds/sk-04s.1/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
A change to the code that decides approvals always waits for the owner's Approve, whatever a project's type or settings say (sk-04s.1).


## Read first
- `docket show sk-04s.1`.
- Docket's spec `~/dev/utils/docket/docs/specs/project-settings.md`, decision 44 and its guards note (read-only).
- `factory/factory.yaml` → `x-house.merge-types.protectedPaths`. sk-cmw just added `docket.toml` and `.agents/closeout.toml`.
- `scripts/check_factory.py` → `REQUIRED_PROTECTED_PATHS` and `scripts/test_check_factory.py`.
- How docket matches the list, rename sides included: `~/dev/utils/docket/crates/docket-core/src/pull/merge_types.rs` (`FactoryPolicy::load`, `Policy::check…`), read-only.
- sk-cmw's report recommendation: `builds/sk-cmw/report.md`, section "Recommendation on the other unprotected files".


## Tickets
sk-04s.1

## Skills
- `tdd` in `test_check_factory.py`:
  - red first: the real `factory.yaml` lacks the new paths;
  - `REQUIRED_PROTECTED_PATHS` requires them;
  - a table missing any one fails the check.
- Rename matching is docket's: read the code and quote the line that checks both sides of a rename. If it doesn't, report that as a docket gap and don't fix it here.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
Add these paths to `protectedPaths`, adjusting names to the real paths and listing what you chose:
- docket's verdict and rules code: `crates/docket-core/src/pull/` in the docket repo;
- close-out: `skills/dispatch/scripts/closeout.py`;
- the stage log: `skills/dispatch/scripts/loop_record.py`;
- the hook list: `agents/claude-hooks.json`, plus `dotfiles` hook paths if they live there.

The list is shared by every repo, so paths are repo-relative. A path that exists in only one repo is fine.

"No tracked project's recorded answers change": run `docket pull show <url> --json` read-only for the open PRs in skills (371 and 377) before and after, and report both verdicts.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml` (`protectedPaths` only), `scripts/check_factory.py` and its tests, `docs/specs/merge-types.md` decision 6's list.
- **Off limits:** docket and foreman repos (read-only).
- **Runner rebuild:** foreman must bump its pin when this merges. The coordinator tells foreman (t807). Say so in the report.
- **Sibling work:**
  - sk-xr6.106 adds factory rows (`factory.yaml` rows; expect a merge).
  - sk-0kq.12 may touch `factory.yaml` `x-house` model keys.
  - sk-4v2.1 and sk-4v2.3 change `closeout.py`/`launch.py`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The tests above, the rename finding and the before/after verdicts are in the report.
- Gates, run with `closeout.py gate sk-04s.1 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.1 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.1-protect-approval-code. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
