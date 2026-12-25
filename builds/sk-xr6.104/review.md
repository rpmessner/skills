# Review: sk-xr6.104 at 30bbf9c

## Standards
- Small change following the existing key-set and error-string patterns. Tests came first: `test_repo_factory_file_accepts_runner_mode` failed first with "unknown key 'runner'".

## Spec
- `house.yaml` gets `x-house.runner: drive`. `check.py` accepts `watch | drive` and refuses other values; a missing key still means watch. `repo_factory.py` prints `Runner: drive`.
- `workers.include` needs no change. `launch.py worker` reads the shared `factory/factory.yaml` `x-house.runnerWorkers`, which already lists reviewer, briefer, writer, answerer, recovery, follow-up and presenter, not the repo's `workers.include`. Foreman's `repo_facts.ex` reads only `x-house.runner` and `differences`.
- **Scope, accepted:** `repo_factory.py` and its test changed so Done-when could print the key, adding an optional field with a default.

## Risk
- Merging this lets foreman's runner drive skills whenever no skills coordinator is live (decision 26). That's the intended effect, and the owner chooses when by ending or starting the coordinator.
- Foreman refuses to drive if a future `differences` note sits on a stage no agent works, or runs past one line. Today's three notes are all one line, on `build`.

Result: pass.
