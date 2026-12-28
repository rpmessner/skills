# sk-0kq.14 report, round 2

## Summary
- Round 2 adds the top-tier rule to `skills/dispatch/models.md`, checks that no fallback entry is a top tier, and fixes a capital letter in the builder-default sentence.
- The Google fallback entries moved from Neon to Carbon, because Neon is the top Google tier. Both Pi and agy are changed.
- Commit: `651f5056` (`fix(sk-0kq.14): keep the Google fallback below the top tier`), on `feat/sk-0kq.14-codex-sol`, local only. Nothing pushed.
- Gates: all eight passed at HEAD `651f5056`, recorded in `builds/sk-0kq.14/gates.json`.

## Which Google model is top tier
No provider listing states a tier. `pi --list-models google` and `agy models` show names only, and Pi gives zero cost for every Google model, so cost does not settle it either. I used these facts:
- Ryan called Carbon "a cheaper Google model" than the Neon default (`builds/sk-xr6.1/brief-r2.md`), so Neon sits above Carbon.
- The factory spec and the house docs use Neon as the top Google model (`docs/specs/factory.md`, Neon first).

So Neon is the top Google tier, and Carbon is the tier below it. Carbon is below top whether Neon or Hydrogen ranks first, since Ryan's ordering puts Carbon under Neon. Hydrogen's place in the ranking is not stated anywhere on this host. If Ryan says Hydrogen is above Carbon, Carbon is still below top, and nothing else changes.

## Changes
- `factory/factory.yaml` (`x-house.models.fallback` only):
  - `agy:gemini-4-neon-medium` → `agy:gemini-4-carbon-medium`
  - `google-ai-ultra/gemini-4-neon` → `google-ai-ultra/gemini-4-carbon`
  - The rest of the list is unchanged. Opus stays off the list. Because only `x-house.models` changed, `verify-factory-stage-log` was not required by the brief. It ran anyway as gate 2, and passed.
- `skills/dispatch/models.md`:
  - The fallback sentence lists the Carbon entries.
  - "The builder default" → "the builder default" (capital letter fixed).
  - New **Top tier** paragraph. It says builds run on mid-tier or cheaper models (Sol, Luna for mechanical chores, or a Google model below top); top-tier models run only when a build truly needs one, with the reason logged; `--complex` and the Sol→Astra step at fix round 2 are covered, with `round --model` keeping round 2 on Sol when it is a different problem; Claude Code stays the fallback; builds never wait for a limit.
- `skills/dispatch/scripts/test_model_fallback.py`: expectations of the real factory list now name Carbon (the fallback list in `FALLBACK_LISTING`, the house fallback test, the limit-walk test, the catalog test, and `model show`). Tests that set their own fixture list, such as the agy screen and limit-hold parsing, are unchanged.
- `launch.py model show` now prints: `Fallback: codex:gpt-6.2-sol, agy:gemini-4-carbon-medium, agy:claude-sonnet-5-5-medium, google-ai-ultra/gemini-4-carbon, claude:claude-sonnet-5-5, anthropic/claude-haiku-5-5, anthropic/claude-sonnet-5-5`.

No `KNOWN` models were in my files, so none changed.

## Evidence
- `test_model_fallback.py`: Ran 29 tests, OK (exit 0).
- `test_harness_question.py`: OK (exit 0).
- Gates at tip `651f5056` (`builds/sk-0kq.14/gates.json`), all exit 0:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- The gate run's base is `a29da7a0…` from the local tracking ref (`base_source: local_tracking_ref`). The brief's base is `fc07f338…`. The gate uses the base the closeout tool resolves, so I did not change it. The earlier record used `a30f996b…`, so that base moved between rounds.
- `gates.json` tip: `651f505648111aba2c28ac0e7b7b84e4a94a6045`.

## Remaining work and open items
- The live Codex CLI edit check (owner-record edit blocked, ordinary edit allowed) still cannot run in this build. It is the remaining live check.
- Pi Sol and Codex CLI Sol share one Codex quota. You accepted this in round 1. It is in `models.md`.
- Foreman coordinator should be told when `factory.yaml` merges.
- agy has no GPT model on this host, so its Claude entry is Sonnet 5.5 medium only (unchanged from round 1).

## Discovered work (not done here, outside this ticket's allowed files)
- `docs/specs/factory.md` line 75 says the quota fallback runs "Neon, then Carbon, then pi", which is out of date with the new list.
- Other role workers list `agy:gemini-4-neon-*` in their harness lists (`factory/workers/writer`, `presenter`, `reviewer`, `answerer`, `briefer`, `recovery`, `follow-up`). They are not the fallback list, so I left them alone.

## State left alone
- `~/.local/state/dispatch/limited.json` was not read or changed.
- No docket command was run, and no ticket status was changed.
- Terminals: gate terminal `t8b0` (`sk-0kq14-gates3`) exited with code 0. No other terminal is open.
