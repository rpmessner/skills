# Report: sk-xr6.94 at ab8d1d0

Build `sk-xr6.94-claude-fallback`, branch `feat/sk-xr6.94-claude-fallback`, base 4b67e32. Commit `ab8d1d0` (one commit). Not pushed; the coordinator owns publication.

## What changed

- `launch.py fallback`: a `claude-code` action for a live Claude Code build in `error`. It reads the limit line from the visible screen above the editor, or from hc's native error. It records `Usage limit` and `Fallback attempt`, marks `claude:<model>` limited, emits the `fallback` factory event, and raises with the next model: `marked claude:X limited; new launches will use Y; running claude build tN cannot switch models in place, so the coordinator restarts it`. Nothing is sent to the session. Any other error, or a non-claude recorded harness, still says `inspect stopped build: hc get <address>`.
- `model_fallback.py`: `CLAUDE_LIMIT` pattern (from the bundle, see Evidence); `LIMIT` now also matches those phrases, so Pi and agy native errors that say "You've hit your session limit" count as limits too; `claude_body(address)` reads the screen above the editor box; `claude_refusal` and `refusal(..., claude=True)` check only the last three lines above the editor, skipping quoted examples and stripping the `⎿` gutter. Pi's screen path (`claude=False`) is unchanged.
- `models.md`: one sentence in the usage-limit bullet.
- Tests: `test_launch.py` (three tests, `claude_build`/`claude_error` helpers), `test_model_fallback.py` (one unit test for `refusal(..., claude=True)`).

## Evidence

Limit text, from the installed bundle `/usr/lib/claude-code/claude` (ELF; `strings -n 10`, searched for limit wording):
- `You've hit your session limit` (also `You've hit your limit`, `You've hit your usage limit`)
- `Usage limit reached`, `the request was rate limited`
- Herdr status states are `idle`, `working`, `done`, `blocked`, `error` (`hc --skill`).

Not found in the bundle: the exact composed line (`· resets <clock>`). The `·` separator and the reset clock in the test fixtures are composed and say so in their comments. No real limit was triggered.

Red then green:
- Before the change, `test_fallback_claude_code_limit_marks_claude_model` failed with `launch: inspect stopped build: hc get t9` (the sk-xr6.92 gap). The non-limit test already passed, as required.
- After the change: the limit test passes (`marked claude:claude-haiku-5-5 limited; new launches will use claude:claude-sonnet-5-5`, the next factory Claude entry since the claude stub is on PATH); the non-limit test passes; the unit test passes.
- Pi and agy: `test_model_fallback` 24/24 OK; `test_launch -k fallback -k agy -k claude` 60 OK; `test_claude_harness` OK.

Final gate, `closeout.py gate sk-xr6.94`, at HEAD `ab8d1d0`, terminal t7r6, exit 0, final line `gates feat/sk-xr6.94-claude-fallback: ok`. Commands, in order:
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

The machine was shared with sk-xr6.93's gate; the run took about 35 minutes.

## Review notes

Ran `code-review` inline (no subagents), Standards then Spec, plus Risk for `limited.json` persistence.

**Standards**
- Fixed: the `CLAUDE_LIMIT` line was 134 columns; wrapped to match `LIMIT`.
- Follows the agy shape: a separate branch in `switch()`, the same `guard()`/turn/`Fallback attempt` discipline, and the same factory event. No shared abstraction added, per the working agreement.
- Declined to judge: whether the file's older long lines should be wrapped (not in this diff).

**Spec**
- All three done-when test items are covered and pass.
- Scope: `launch.py` changes are inside `switch()`'s fallback action; `model_fallback.py` changes are `refusal`, patterns, and two new helpers beside it.
- Open, Important: a Claude mark has no reset time (see Risk).
- Open, Minor: only `error` is handled, as the brief says. Whether Herdr reports `error` for a Claude limit (rather than `idle` or `blocked`) is unverified. Agy accepts four states.

**Risk**
- Confirmed, Important. Proof level 4 (ran code): `fb.update('claude:claude-haiku-5-5', <composed limit line>)` stores `until: None`, and `fb.limits()` keeps it active. `reset_time` returns `None` for the composed text. So a Claude mark never expires on its own; it clears only with `launch.py reset-limit claude:claude-haiku-5-5`. Cost: the claude entries stay excluded until someone clears them. Safe direction: no retry on a limited model. I did not guess an expiry. Options for the coordinator: (a) keep it (current, fails safe) and clear by hand; (b) add a reset-clock parser once a real Claude screen is captured.
- Cleared, proof level 4: the broader `LIMIT` leaves Pi's `429` native detection unchanged, and `native_refusal('Error text with no limit')` is still `None`. The Pi screen path is unchanged (`claude=False`), and the Pi and agy tests pass.
- Cleared: `update()` persistence is unchanged; only the new `claude:` key is written, through the same locked path.

Verdict: Ready with the one open Important item above (no reset time for Claude marks). Not fixed in this build, because fixing it means guessing an expiry or a format.

## Remaining

- Decision for the coordinator: keep the Claude marks indefinite (current), or allow a parser once a real screen is captured.
- Unverified: a live Claude Code limit screen, and the Herdr state it reports. The fixture is composed from bundle strings.
- Not done: idle or blocked Claude builds (the brief limits this to `error`).

## Try it

Not user-facing. No preview, browser or walkthrough.
