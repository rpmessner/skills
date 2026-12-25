# sk-gmv.3 report: delete dispatch build scores

Status: complete. Commit `fe6ebd6d` on `chore/sk-gmv.3-delete-scores`, gates passing at that HEAD.

## What changed

- Deleted `skills/dispatch/scripts/scores.py` and `test_scores.py`.
- `loop_record.py`: deleted `SCORES_PREFIX`, `score_config`, `build_stages`, `_publish_minutes`, `measure_scores`, `append_scores`.
- `closeout.py`: deleted the `append_scores` call and its error print in `retire`.
- `closeout.py`: one deviation, see below. `build_stages` had a second caller, the `retire --abandon` guard. Its latest-build lookup now lives in `closeout.py` as `latest_build_stages`, with the same body.
- `test_closeout.py`: deleted `test_retire_records_declared_scores_from_the_first_publish`; removed the `- Scores:` assertion from the pull-request-records test and from the design-round test.
- `test_isolated_imports.py`: removed the `scores.py` entry from the importer list (the file no longer exists).
- `closeout.md`: removed the sentence about `retire` appending `Scores` and running `scores.py`.

## Deviation from the brief

The brief said to delete `build_stages` and its callers. The audit listed only the `append_scores` call site. `closeout.py:464` also calls `build_stages` in the `retire --abandon` guard, which checks that the latest build has a logged `end` and finds its current stage. Deleting the function outright would have changed that guard. I kept its behaviour by moving the same body into `latest_build_stages`. `test_closeout`'s abandon tests cover this path and pass.

## Stop checks

- `rg` of `- Scores:` readers in foreman (code, excluding `builds/`): no matches. Only the old `builds/*/loop.md` data files contain `- Scores:` lines, which the brief says to leave. Nothing to stop for.

## Left in place (out of scope)

- `factory/factory.yaml` declares scorers and a benchmark (`build_to_publish_minutes`, `first_publish_no_fix`, and so on) and `scripts/check_factory.py` validates them (`SCORE_SOURCES`, `scoring_config`). Nothing reads them after this change. Removing them changes the factory file and its checker, which are not in the brief's allowed list. Suggest a follow-up ticket for the owner.

## Evidence

- `rg` for `scores.py|test_scores|measure_scores|append_scores|build_stages|score_config|_publish_minutes|SCORES_PREFIX|Scores:` across the worktree (excluding tickets, builds, research): no callers remain. Remaining hits are the factory scorer declarations above and unrelated `evals/code-review` names.
- Focused unit runs with `XDG_STATE_HOME` unset: `test_closeout -k abandon -k retire -k design`, 102 tests, OK. `test_loop_record`, 97 tests, OK. `test_isolated_imports`, 2 tests, OK.
- The first focused run had `XDG_STATE_HOME` set and failed 32 tests on `pi --list-models`. This is the known leak the coordinator flagged. Not caused by this change.
- Self-review of the diff for Standards and Spec: the diff is deletions plus the one helper move above. Not run as the full `code-review` skill with separate axes; no Critical or Important findings from the self-review. Risk axis: no persistence, wire format or public API change. `loop.md` files are only read by the deleted scores code, so old `- Scores:` lines are inert.

## Gate run

Command (run from `~/dev/utils/skills`, after the commit, with `XDG_STATE_HOME` unset per coordinator t80b; terminal `t80m`, script `/tmp/claude-1000/s/648607209186/scratchpad/run-gates.sh`):

```
env -u XDG_STATE_HOME python3 ~/dev/utils/skills-worktrees/sk-gmv.3-delete-scores/skills/dispatch/scripts/closeout.py gate sk-gmv.3 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Result: all eight gates ok; `gates chore/sk-gmv.3-delete-scores: ok`; `GATE_EXIT=0`. Passing HEAD `fe6ebd6d`.

## Remaining work

- None for this ticket. Not pushed, no PR (coordinator owns publication).
- Follow-up suggested: decide whether the factory's scorer and benchmark declarations go too (see Left in place).

## Commits

- `fe6ebd6d` chore(sk-gmv.3): delete dispatch build scores
