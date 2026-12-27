# sk-0kq.14 report: new builds start on Pi Sol; fallback list extended

Branch `feat/sk-0kq.14-codex-sol`, HEAD `03fb97406981d19a3be04e49c4646a18fa709ed7`. Not pushed. No PR opened.

## What changed

- `factory/factory.yaml`: `x-house.models.fallback` is now the seven-entry order from the brief:
  1. codex `gpt-6.2-sol`
  2. agy `gemini-4-neon-medium`
  3. agy `claude-sonnet-5-5-medium`
  4. pi `google-ai-ultra/gemini-4-neon`
  5. claude `claude-sonnet-5-5`
  6. pi `anthropic/claude-haiku-5-5`
  7. pi `anthropic/claude-sonnet-5-5`

  Opus is no longer a fallback entry. It stays the complex-slice model. `complexSlice`, `stepUp`, `stuckReview` and the gates are unchanged.
- `factory/workers/builder/worker.md`: builder model is `openai-codex/gpt-6.2-sol` on Pi (was `anthropic/claude-haiku-5-5`).
- `skills/dispatch/models.md`: documents the new order and default, and that Sol is now the first fallback entry rather than the last.
- Tests: `test_model_fallback.py`, `test_harness_question.py`, `test_launch.py` (see below).

Commits: `cf589593` (config and docs), `03fb9740` (tests).

## Coordinator decision on agy

agy lists no GPT model on this host, so the owner's "Claude and GPT pool" entry became Sonnet medium only (`agy:claude-sonnet-5-5-medium`). The coordinator said to put this in the PR body for the owner to see.

## Evidence

- Gates (`closeout.py gate sk-0kq.14`, all exit 0, recorded in `builds/sk-0kq.14/gates.json` at tip `03fb9740`):
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- `test_model_fallback`: 29 tests OK. New tests walk every fallback entry across harnesses in order, check `catalog()` lists each entry under its own harness, and check `model show` prints the factory order.
- `test_launch`: 375 tests OK on the final tree. Before the fixture change it had 46 failures. The cause was the test fixture copying the real factory, so the builder and fallback changes broke tests written for the old order. `setUp` now pins the copied factory to the pre-change builder (Haiku) and fallback list. The mechanism tests keep their meaning. The new list is covered by `test_model_fallback`, not by `test_launch`.
- `test_harness_question`: passes. When the builder is limited, the next pick is now Codex CLI Sol (`- Harness: codex`, `- Model: gpt-6.2-sol`), not Pi Sol.

## Not done: live check

The live Codex CLI edit check is not run. The brief's check is: an owner-record edit is blocked and an ordinary edit is allowed, from a real Codex CLI session. It needs a live session, which this build cannot start. Please run it before relying on the Codex entry.

## Risks

- Pi Sol and Codex CLI Sol share the Codex quota. The owner accepted this. A limit on one blocks the other.
- The builder default change takes effect at the next launch after the factory change merges. The foreman coordinator must be told when `factory/factory.yaml` merges (per the factory.yaml merge note).

## State left alone

- `~/.local/state/dispatch/limited.json` and `~/.local/state/dispatch/model` were not read, changed or deleted. `launch.py model show` on this machine prints `Ignored: ~/.local/state/dispatch/model`. That per-host file predates this change.
- No tickets changed status. No docket question, hold, release or go ran against the real repo.
- No processes were stopped by name. A second gate attempt was refused because the first run's supervisor was still live. I let that run finish and did not kill it.
