# sk-biw, round 2: steps 2 to 4 in one pull request

Same builder guide as your first brief (`builds/sk-biw/brief.md`, top half; the canonical copy is `skills/dispatch/builder.md`). Same ticket, same worktree. Coordinator: t82n.

- Worktree: ~/dev/utils/skills-worktrees/sk-biw-1-new-guides
- Branch: chore/sk-biw-2-4-delete-scripts (already made from origin/main 1065425e; you're on it)
- Main checkout: ~/dev/utils/skills

## Goal

Do sk-biw's Details steps 2, 3 and 4 together, in this one branch (`docket show sk-biw --json`). The owner answered sk-q-0a2cee0d44cc2588: steps 2 to 4 become one pull request. Delete each file together with its tests:

- Launch side: `launch.py`, `model_fallback.py`, `recheck.py`, `repo_factory.py`, `go-state.py`, `handoff_model.py`, `hc-contract.py`, `hc_version.py`.
- Fixed-route checks: `check_factory.py`, `check_factory_schema.py` and the `verify-factory-stage-log` skill (and its `catalog.toml` entry).
- Publishing side: `closeout.py`, `loop_record.py`, `merge_queue.py`, `worktree_sweep.py`, `sync-main.py`, `clear_checks.py`, `validate_result.py`, `preview-cleanup.py`, `file-design-question.py`, `docket_contract.py`, `docket_query.py`, and `skills/dispatch/closeout.md`.

Also remove what only existed for them, such as `skills/dispatch/brief-template.md`, `test_try_it_brief.py` and `test_closeout.py`, and fix every pointer in the skills, README, AGENTS.md and catalog that names a deleted file.

## Facts the ticket lacks

- **The owner's rule** (instruction f3f641ac5b40 and ~/dev/AGENTS.md "Build it into the tool"): don't port the deleted code anywhere, and don't write replacement scripts, checks or hooks. Existing scripts may only shrink.
- **Kept on purpose:** `ask.py` and `instruct.py` (the ticket's Leaves alone), plus the guards against destructive commands, leaked secrets and unapproved merges. Both kept scripts import files on the delete list:
  - `ask.py` imports `docket_query`, only for `unique_keys` (a duplicate-key JSON hook);
  - `instruct.py` imports `docket_query.unique_keys`, `handoff_model` (State, always, step) and `loop_record` (`fields`, reading loop.md).
  Make them work without those imports by shrinking: drop the feature, don't copy the deleted code in. If dropping something loses a behaviour that matters (for example, `instruct.py` refusing an illegal outcome transition), stop before deleting, and send me a `[sk-biw question]` with what would be lost and your recommendation.
- **Other skills that check deleted files:** `.claude/skills/verify-merge-approval/check.py` checks `closeout.py approved`. If a kept skill or check exists only to test a deleted file, it goes too. Name each one in the report.
- **`scripts/link.py`:** it calls `docket_contract` after `--apply`. Remove that call. Docket drops the launcher from its install check in docket PR 660 (docket-euh.7), which merges after this PR.
- **What still depends on these files:** docket's last old-route build, n0r.10 (docket #648), still uses `closeout.py` until it merges. This PR merges only after that, but you can build now. Nothing else running needs them: form-engine and dotfiles are clear, and the dotfiles hooks that called `go-state.py` are gone (dot-qel).
- **Tests:** run the tests for what remains, `python3 scripts/check.py`, and the dispatch and scripts suites under `run_tests.py`, one at a time under `nice -n 19`. Leave the full checks to me. Expect the list of full checks to shrink, since the verify-factory-stage-log checks go.
