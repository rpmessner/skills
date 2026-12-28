# sk-04s.9 round 3: report

Branch `feat/sk-04s.9-stage-skips`, worktree `skills-worktrees/sk-04s.9-stage-skips`. Passing HEAD: `33e0bf88` (merge of main, on top of the round-2 head `d0ac8dc5`).

## Commits this round

- `33e0bf88` chore(sk-04s.9): merge main into feat/sk-04s.9-stage-skips

## Main merge: fetch blocked, cached origin/main used

`git fetch origin main` failed: `git@github.com: Permission denied (publickey).` I merged the cached `origin/main` ref, `d19d9d92` (Merge PR #406, sk-04s.8 visual skip). That ref may be older than the remote. Re-run the merge against a fresh `origin/main` once SSH works, and check that its result matches this one before publishing.

## Conflict resolutions

- `factory/factory.yaml`: both `building` → `reported` edges kept, each with its own guard.
  - `review_skipped`, `visible`, `try_it_applies` → `trying` (main's row, `log_try_it`, `start_presenter`).
  - `review_skipped`, `visible`, `try_it_skipped` → `writing_pr` (my row, `start_pr_writer`).
  - Comments above each row name its case. The build stage's `to:` entries now say that a visible review skip with try-it applying goes to try-it, and that a visible build with both skipped goes to publish.
- `.claude/skills/verify-factory-stage-log/FactoryTables.tla`: both `publish visible` rows kept in sorted order: `build, skip review` → `try-it, publish` (main) and `build, skip review and skip try it` → `publish` (mine). `check.py` regenerates the file from the code, and the result matches.
- `skills/dispatch/scripts/closeout.py`, four hunks:
  1. `try_it_skip(ticket)` and `visual_review_skip(ticket)` both kept.
  2. `publish_skips_review` docstring merged: a visible change skips review only by settings; its try it still runs unless docket also skips it, and then publish goes straight from build. A non-visible change skips at build or publish, as before.
  3. `publish_skips_review` rule: for a marked change, `visual_review_skip` at build, try-it or publish (main's rule). The `try_it_skip` gate I had added is removed. With try-it applying, the review skip now goes on to try-it, which the factory allows. The `publish_skips_try_it` comment is updated to match.
  4. Publish recheck on a moved base: `visual_review_skip if a.marked else review_skip` for review, plus my `try_it_skip` recheck.

## Tests

- Kept every test from both sides. `test_launch.py` and `test_closeout.py` merged without conflicts.
- The visible both-skips test the brief asks for already exists from round 2: `test_visible_change_skipping_review_and_try_it_publishes_straight_from_build` (build → publish, no try-it, review and try-it skipped events at build). I did not add a duplicate. It sits next to main's `test_visible_change_skips_review_by_settings_and_still_runs_try_it`.
- `test_closeout -k visible`: 8 OK.
- `test_launch.py`: 398 OK (741 s under load of about 30; one child `launch.py go` run was quiet for a while and then finished).
- `test_factory_step.py`: 30 OK.

## Verification at the passing head

- `verify-factory-stage-log/check.py`: NoFaults 918 states, OneFault 3456 states, no rule breaks. `FactoryTables.tla` regenerated, no conflict markers.
- `mutants.py`: exit 0, 32 caught, 0 MISSED.
- `test_generated.py`: OK (3 tests).

## Gates

Command, from `~/dev/utils/skills`, at `33e0bf88`:

```sh
python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.9 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Result: `check_gate sk-04s.9: ok`, `gates feat/sk-04s.9-stage-skips: ok`, exit 0. Log: `/tmp/claude-1000/s/346922397004/scratchpad/gates-r3.log`.

## Decisions

- The try-it skip guard was agreed with t807 in round 1 (t82n relayed "You may now edit factory.yaml"). No new question this round.
- A visible change's review skip no longer requires a try-it skip. That is main's rule, and the factory now routes a visible review skip with try-it applying to `trying`. This is the one behaviour change from my side of the merge.

## Foreman implications (report only, not edited)

- `Runner.tla` `PublishOnlyReviewedHead`: visible builds may publish without a review head only when `review_skipped` holds. Main's `reviewWaived /\ ~visible` changes to a visible `review_skipped`. The both-skipped path (build → writing_pr) is the only visible path that publishes from build.
- `VisibleTriedBeforePublish`: accept `tried = head \/ tryItSkipped`, as in round 2.
- `VisibleDesignFirst`: accept `picked \/ designSkipped`, as in round 2.
- The mutant `visible_skips_try_it` in `build_model_tlc_test.exs` still applies, because it has no settings guard.

## Known gaps

- Multi-ticket builds: the design and try-it skip checks cover only the launch's ticket (unchanged from round 2).
- Pick approval: a Design line counts as picked, not the approved record (unchanged).
- `origin/main` is the cached `d19d9d92`, not a fresh fetch (see the merge section).
- Test timeouts of 10 seconds are load-sensitive. Under load of about 30 the suite can time out; no timeout was raised.
