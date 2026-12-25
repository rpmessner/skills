# Review: sk-gmv.3 at fe6ebd6

## Standards
- Deletions only, apart from one helper move: 13 lines in, 275 out.

## Spec
- Deleted: `scores.py`, `test_scores.py`, and the scores functions in `loop_record.py` (`SCORES_PREFIX`, `score_config`, `build_stages`, `_publish_minutes`, `measure_scores`, `append_scores`). Also the `append_scores` call in retire, and the `closeout.md` sentence.
- **Deviation, accepted:** `build_stages` had a second caller, the `retire --abandon` guard. Its lookup moved into `closeout.py` as `latest_build_stages`, with the same body, so the guard behaves as before.
- **Stop check done:** nothing in foreman's code reads `- Scores:` lines.
- `rg` finds no callers left. The focused retire, abandon and design tests, `test_loop_record` and `test_isolated_imports` pass.

## Risk
- No persistence or interface change. Old `- Scores:` lines stay in existing `loop.md` files.
- Left for later: `factory.yaml`'s scorer and benchmark declarations and `check_factory.py`'s validation of them, which nothing reads now. Removing them edits `factory.yaml`, which pauses the runner until its pin updates, so that's a separate ticket.

Result: pass.
