# Review: sk-ax0.12 at 64eb5248 (base a30f996b)

## Spec
- `model_fallback.py` moved by a pure `git mv` (100% rename) into `skills/dispatch/scripts/harness/`. Harness runtime, worker selection, guards, command construction and session lookup are extracted to `harness/runtime.py` (723 lines), and launch.py drops 708. The command line, stages and loop code stay in launch.py. `model show` matches main. recheck.py, go-state.py and loop_record.py import from the new path. No code outside skills imports model_fallback (only notes in dotfiles and docket mention it). The test_hc_calls scan widened and finds the same calls.

## Standards
- Moved functions have the same AST as before. The `claude_session_id` name is kept in launch.py because closeout.py looks up the launch namespace by string. That's correct, and the 73 failures it would have caused were caught by the gates.
- Minor: commit subjects aren't in the `type(sk-ax0.12): …` form. Not worth a round.

## Risk
- Merge order: sk-0kq.13 edits `valid_agy_spec`, now in `harness/runtime.py`. sk-0kq.14, the sk-04s builds and sk-xr6.117 edit launch.py near the moved code. Git follows the rename of `model_fallback.py`, but not the extraction from launch.py. Publish this last among those, and resolve the conflicts at its publish (or in a round if large).

Verdict: pass.
