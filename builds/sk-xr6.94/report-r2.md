# Report: sk-xr6.94 round 2 at 512774b

Build `sk-xr6.94-claude-fallback`, branch `feat/sk-xr6.94-claude-fallback`, base 4b67e32. Round 1 was `ab8d1d0`. This round adds `512774b`. Not pushed.

## What changed this round

Review finding (Important, Spec/Risk): the shared `LIMIT` pattern had been widened to match Claude Code wording, which changed how Pi and agy errors were read.

- `model_fallback.LIMIT` is back to its base pattern (the diff shows only the new `CLAUDE_LIMIT` definition added above it).
- `claude_refusal` tests a native error against `CLAUDE_LIMIT` or `LIMIT` explicitly, so the Claude path still reads its native message.
- New unit test `test_pi_and_agy_refusal_do_not_take_claude_code_wording_as_a_limit`: a Pi error line or native message reading "You've hit your session limit" is not a limit. It failed red against the widened pattern and passes now.

## Evidence

- Red: the new test failed on `"Error: You've hit your session limit" is not None` before the restore.
- Focused suites, after the change:
  - `test_model_fallback` plus `test_claude_harness`: OK.
  - `test_launch -k fallback -k claude -k agy`: 60 tests, OK.
- Final gate, `closeout.py gate sk-xr6.94` from the main checkout, at HEAD `512774b`, terminal t7rt, exit 0, final line `gates feat/sk-xr6.94-claude-fallback: ok`. Commands, in order:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

## Review notes

Code-review, Standards then Spec, plus Risk for persistence, run inline in this session.

- **Standards**: no new findings. The round fix narrows the diff.
- **Spec**: the round finding is fixed. The Claude path still records `Usage limit`, marks `claude:<model>`, and names the next model; a non-limit error still says "inspect stopped build".
- **Risk**: Pi and agy detection is back to base, verified by the new test. The earlier open item stands: a Claude mark has no reset time (`reset_time` returns `None` for the composed text), so it stays active until `reset-limit` clears it. Not changed this round; it needs the coordinator's decision (see round 1 report).

## Commit notes

- The first attempt at committing this round was refused by the `block-sensitive-commit.sh` hook with "Cannot verify docket lint approval" and "No closing quotation". The hook parses the commit command with `shlex`, and the apostrophes in my message ("You've", "Pi's") broke its quote parsing. The staged files are not lint-protected. Nothing was committed by the refused attempt.
- The commit went through with the same message written to a file and committed with `git commit -F <file>`. The guard was not changed or bypassed.

## Remaining

- Coordinator decision: keep Claude limit marks indefinite until `reset-limit` (current), or add a reset-clock parser once a real Claude screen is captured.
- Unverified: a live Claude Code limit screen and the Herdr state it reports (`error` is assumed, per the brief).

## Try it

Not user-facing. No preview, browser or walkthrough.
