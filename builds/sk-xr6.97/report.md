# sk-xr6.97 report: `launch.py round --model`, and a stale step_up grant no longer blocks a fix round

Status: complete. Gates pass at HEAD `281b9c96`.

## What changed

Commits on `fix/sk-xr6.97-round-model`:

- `189c1f29` launch.py round takes --model; a stale step_up grant covers a plain fix round
  - `skills/dispatch/scripts/launch.py`
  - `skills/dispatch/scripts/test_launch.py`
- `281b9c96` models.md: name round --model and the explicit-model rules
  - `skills/dispatch/models.md`

Behaviour:

1. `round <ticket> --model <spec> --from <file>` validates the spec like `restart --model` (`MODEL_SPEC_ERROR`, shared with restart's check). A limited explicit model is refused in `main()` before anything is written, so no round, brief or loop change is left behind.
2. An explicit model wins over stuck-review and step-up for that round. On a live build with the same harness, the model is switched in place (`/model`, confirmed on screen) and the round is sent. On a gone build, a new session starts on the chosen harness in the same worktree and Herdr space, and the switch is recorded as `- Switch model:` with Harness and Model updated.
3. A live `step_up` grant is redeemed for a `fix_round` that does not step up. A line is printed to stderr: `launch: <ticket>: redeeming the step_up grant for this fix round; it does not step up`. Only that job pair is widened. Other pairs still use `slot_ask` and refuse on a mismatch (`test_round_cannot_use_another_jobs_grant` still passes).
4. Selection without `--model` is untouched. The stuck-review and step-up branches are gated on `model is None` as before.

## Evidence

Focused tests, red first, then green. The five new tests failed before the change. The stale-grant failure reproduced the ys4 refusal verbatim (`slot granted to step_up, not fix_round`).

New tests in `test_launch.py`:

- `test_round_model_starts_claude_on_a_gone_pi_build`: the first red test from the brief. Claude Code session in the worktree with the round brief; `Harness: claude`; `Switch model: claude:claude-sonnet-5-5`.
- `test_round_model_switches_a_live_pi_build_in_place`: `/model openai-codex/gpt-6.3-astra` typed, round sent to t9, no `hc run`.
- `test_round_model_refuses_a_limited_model_without_writing`: refused, loop bytes unchanged, no brief, no hc send or run.
- `test_round_model_refuses_a_malformed_spec_like_restart`.
- `test_stale_step_up_grant_covers_a_fix_round_that_does_not_step_up`: redeems `step_up` id 42; no model switch; round sent.
- `test_round_model_wins_over_stuck_review_on_a_live_build`: stuck round 4 with Fable listed; explicit Astra is typed, not Fable.

Pre-change baseline: `python3 -m unittest test_launch` ran 357 tests, OK (564 s).

Final gate, via `closeout.py gate sk-xr6.97`, run from the main checkout root with `TMPDIR=/var/tmp` and `--gate-timeout 5400`. Gate terminal `t7w4` exited 0 and printed `check_gate sk-xr6.97: ok` and `gates fix/sk-xr6.97-round-model: ok`. Gate list, in order:

```
python3 scripts/check.py
python3 .claude/skills/verify-factory-stage-log/check.py
python3 .claude/skills/verify-factory-stage-log/mutants.py
python3 .claude/skills/verify-merge-approval/check.py
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts
```

The first gate attempt, terminal `t7w3`, was refused before any check ran: `run at the root of the main checkout`. I restarted it from the main checkout. Nothing from that refusal was recorded.

## Review findings

Ran `code-review` in this session, axes sequential, no subagents.

**Standards.** No Critical or Important findings. One line was over the file's 120-column norm; wrapped. Docstring and naming follow the surrounding slot helpers.

**Spec.** Every Done-when item is covered by a test or the models.md edit, with two deviations listed below. No unrequested scope: restart's rules, docket, factory.yaml and the no-`--model` selection are untouched.

**Risk (grant redemption, concurrency).**
- The inherited step_up path goes through the same `require_grant` (expiry and job checks) and `permit.redeem`, so the receipt fence and `redeem_slot`'s job/identity checks apply. `permit.job` is set to `step_up`, but it is read only in the already-redeemed branch, which a round never reaches.
- `main()` reads `limited.json` before taking `ask.git_lock()`. `limits()` is a pure read, so a race only means a refusal could be checked against a mark that changed a moment earlier. Not a correctness risk.
- No persistence format, wire format, public API or shared config changed.

## Deviations and open items

1. **restart does not refuse a limited explicit `--model`.** The brief says "as `restart` does". Reading `start()`, `restart --model X` with X limited launches X with no check (the limit logic only runs when `model is None`). I implemented the refusal for `round` as the decision says, and did not change restart, which is off limits. Pre-existing; decide whether restart should match.
2. **A live build with a harness change is refused, not switched.** The decision says "a change opens a new session in the same worktree and Herdr space". I applied that to gone terminals only. A live build on another harness raises `round --model needs <spec>; a pi build cannot switch harness in place; ask Ryan`, since opening a second session beside a live one breaks one-writer-per-worktree. Confirm this reading.
3. The `models.md` text states both of the above.

## Remaining work

None for sk-xr6.97. Items 1 and 2 need a decision, noted above.

## Commits

- `189c1f29`
- `281b9c96` (HEAD, gates pass)

Worktree clean at `281b9c96`. Launched and waited on terminals: `t7w3` (refused gate, exited 2) and `t7w4` (gate, exited 0). Both are scratch gate terminals and have exited.
