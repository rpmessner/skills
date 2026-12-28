# Review: sk-0kq.16 at fb8d16a6

## Standards
- No Critical or Important findings.
  - Availability for one admission is in `BuildModels`, which reads Max usage only when a Claude Code candidate is reached, and at most once.
  - The fallback list's `choose` gains an `admit` filter instead of a second chooser.
  - The new-session command is factored into `new_build_command` and reused by the stuck-round handoff.
  - `available_model` stays as a thin wrapper, so sibling branches that call it (sk-0kq.18) still merge.
- The refactor of `launch.py` is large (about 270 lines). The full suites, the factory model check and the mutants all pass.

## Spec
- `complexSlice` is `claude:claude-opus-5-5` with Pi Astra as fallback. `stuckReview` is `claude:claude-fable-5-2` after 3 fix rounds. `claudeMaxWeeklyUsedPercent: 70` is validated by `check_factory.py` (an integer from 1 to 100).
- At 70% or more, or when usage is unreadable, stale or expired, Claude Code is skipped with a reason. It reads the account-wide `Weekly (7-day)` row, not Fable's separate bucket. This applies to starts, resumes and rounds. Active turns, chats and coordinators are untouched.
- A stuck round that needs a harness change refuses while the old terminal is live, printing the `hc kill` and rerun commands as agreed. After the terminal exits, a new Claude session starts in the same worktree with the same commits and `Switch harness`/`Switch model` recorded.
- The ordinary fallback order and Sol→Astra at round 2 are unchanged.
- Foreman's finding is fixed: the `reported` row is now `source: world`, and `check_factory.py` refuses an event with more than one source (red then green).
- A real usage read is shown, with no account details: weekly 26%, reset 2026-12-31.

## Risk
- `factory.yaml` changes, so foreman's runner watch stops comparing until the pin moves. I tell foreman's coordinator at merge.
- Complex builds will draw on Max until 70%. No paid model turn was tested; launches used fakes.
- Merging alongside sk-0kq.18 and sk-xr6.121 (both edit `launch.py`): whichever lands later needs a clean merge and the full suites. The combined queue will catch a semantic break.

Verdict: pass.
