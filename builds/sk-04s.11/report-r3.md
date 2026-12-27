# sk-04s.11 report, round 3

Branch `feat/sk-04s.11-trial-carry`, passing HEAD `09ffca3d`.

## Change

Round 3 restricts the tried-paths rule to the try-it record, as review-r2 asked.

- `review_covers_start(a, reviewed, stage)` now takes the stage. It computes `tried` (the paths the build changed, from the merge base with the target to the tried head) only when `stage == 'try-it'`. For review it passes `tried=None`, which is base behaviour.
- `publish_skips_review` passes `current` as the stage.
- Commit `09ffca3d fix(sk-04s.11): apply the tried-paths rule only to the try-it record` (closeout.py and test_closeout.py).
- Earlier commits on this branch are unchanged: `620b18e4` (try-it carry), `2e199097` (closeout.md step 6 wording).

## Tests

- `TrialCarryTest` (5 tests): OK.
  - documents-only commit keeps the trial
  - clean base merge leaving tried files keeps the trial
  - clean base merge changing a tried file makes the trial stale
  - review still covers the publish head after a clean base merge that changes a path the build changed (new this round)
  - gate receipt is not carried across a base merge

## Gates

Command: `closeout.py gate sk-04s.11 --gate-timeout 5400` from `~/dev/utils/skills`, with the eight `--gate` commands:

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Result: all eight exit 0 at tip `09ffca3d` (`builds/sk-04s.11/gates.json`, `"tip": "09ffca3d6ccb77456aa31e89d7ce085d2a16ea90"`). Terminal t89m printed `gates feat/sk-04s.11-trial-carry: ok`. The receipt's base is `a30f996b` (local main tracking ref), which moved from `06ffe736` after the original base.

## Review (inline, round-3 diff)

- Standards: no Critical or Important findings. The change follows the existing `record_walk` and helper patterns.
- Spec: matches the review-r2 item. Try-it carries across documents commits and clean base merges that leave tried paths alone. Review keeps base behaviour. Gate receipts are not carried.
- Risk: no Critical or Important findings. Review is back on base behaviour. The try-it path fails closed on merge-base errors.

## Remaining gaps

- A stale try-it refuses publish with `TRY_IT_STALE` instead of sending the build back to try-it. The stage transition lives in `launch.py`, which is out of scope. Accepted in review-r2.
- No publish-level test for `TRY_IT_STALE`. The unit case covers the stale result.
- Tried-path limitation: a build file whose content at the try-it head equals its content at the latest merged base commit is not in the tried set, so a later base change to that file would not stale the try-it. Judged minor.
- Flake note from round 1 and round 2: under machine load (36–58 on 16 cores), subprocess tests in `test_closeout` and `test_launch` timed out at 10–20 s. Round 1 failed with 95 errors and 2 failures. The reruns passed. Round 3 ran clean on this machine state.
