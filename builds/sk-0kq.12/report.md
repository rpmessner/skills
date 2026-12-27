# sk-0kq.12 report

Runner workers now run on Claude Code and fall back to agy only. Ordinary builds are unchanged.

## What changed (commit 21f09046)
- Seven `factory/workers/*/worker.md`: `harness.type` pi → claude. Each carries its own `x-house.fallback` of agy models at the same reasoning level.
- `launch.py` `launch_worker`: a worker with `x-house.fallback` uses only that list when its model is limited. It takes the first listed, unlimited agy entry. If none is left it raises a clear error naming the worker, the claude model and the agy list, and never touches Codex or the factory list. A worker without `x-house.fallback` takes the old path.
- `docs/specs/factory-runner.md` decision 37 and `skills/dispatch/models.md` updated.
- `factory.yaml` did NOT change, so foreman's runner is not paused. `model_fallback.py` did not change.

| worker | old | new (reasoning kept) | agy fallback order |
|---|---|---|---|
| recovery, reviewer, briefer, answerer, follow-up | pi `anthropic/claude-opus-5-5` high | claude `claude-opus-5-5` high | neon-high, carbon-high, hydrogen-high |
| writer, presenter | pi `anthropic/claude-haiku-5-5` medium | claude `claude-haiku-5-5` medium | neon-medium, carbon-medium, hydrogen-medium |

I kept Opus 5.5 rather than 5-6 so the tier version doesn't move. `--effort` passes through to claude, so no reasoning level was dropped.

## Evidence
- Tests in `test_launch.py` (the old pi expectations were rewritten):
  - Each of the seven workers resolves to its `claude:` model, with its effort.
  - With that model limited, each resolves to its agy model.
  - With the first agy model also limited, it moves to the next one.
  - With claude and agy both limited, it refuses and spawns nothing. The message names claude and agy but not codex, even with Codex and pi models listed.
  - An ordinary pi worker's complex fallback (`openai-codex/gpt-6.3-astra`) is unchanged.
- I wrote the code before the tests in this session, so I never watched them fail first. The first full run failed on four stale pi/agy test assumptions. I fixed those and the final gate is green.
- Gate command: `closeout.py gate sk-0kq.12 --gate-timeout 5400` with the 8 listed `--gate` commands in order, run in terminal t83d. Result: `gates feat/sk-0kq.12-workers-claude: ok` at HEAD 21f09046. The gate terminal t83d has exited and needs no kill.
- Live agy start: not probed. I left the real `limited.json` alone (agy neon-high, neon-medium and carbon-medium are marked). With the current marks the fallback would pick `gemini-4-carbon-high` (high tier) or `gemini-4-hydrogen-medium` (medium tier). Neither has been confirmed to start.

## Review notes
- Standards: the fallback is data in each `worker.md`, with no new abstraction. Duplicating the list across seven files is deliberate, because `factory.yaml` was off-limits.
- Spec: all four done criteria are covered.
- Risk (config):
  - `x-house.fallback` is validated at launch only (it must be a non-empty list of `agy:` entries). `check_factory.py` ignores it, so a typo shows up when a worker launches.
  - These workers now draw on the shared Claude subscription limit, as the ticket says.
- Unverified: a live claude worker start (tests use stubs), and a live agy start.
- Discovered work: have `check_factory` validate `x-house.fallback` in a runner `worker.md`.
