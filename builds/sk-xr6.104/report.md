# sk-xr6.104 report

## Summary
`.factory/imports/house.yaml` now has `runner: drive` under `x-house` (decision 35). `check.py` rejected the key, so it now accepts `x-house.runner: watch | drive` and refuses other values. `repo_factory.py` prints `Runner: drive`. Commit 30bbf9ce on feat/sk-xr6.104-runner-drive.

## Evidence
- Red first: `test_check.test_repo_factory_file_accepts_runner_mode` failed with "unknown key 'runner'" before the change; passes after. `test_repo_factory.test_runner_mode_is_read_and_printed_only_when_set` covers the read, the print and the refusal.
- `python3 scripts/check.py`: 0 errors. `python3 skills/dispatch/scripts/repo_factory.py` prints `Runner: drive` on its second line.
- Gate command: `env -u XDG_STATE_HOME closeout.py gate sk-xr6.104 --gate-timeout 5400` with all 8 `--gate` commands from the brief, in order. Result: `gates feat/sk-xr6.104-runner-drive: ok`, at HEAD 30bbf9ce (terminal t80s, exit 0).

## workers.include: no change needed
- `launch.py worker` (`launch_worker`, launch.py:638) does not read `house.yaml`'s `workers.include`. It reads `factory/factory.yaml` and accepts a worker if it is in `checker.runner_worker_names(manifest)`, then loads `factory/workers/<name>/worker.md` from the shared factory dir.
- `factory/factory.yaml` `x-house.runnerWorkers` (line 563) already lists reviewer, briefer, writer, answerer, recovery, follow-up and presenter. The code refuses to put builder or coordinator there.
- So `workers.include` stays `coordinator` and `builder`. In `house.yaml` it only selects which shared workers the repo imports.
- Foreman's runner has no reference to `workers.include`. It reads `x-house.runner` and `x-house.differences` in `lib/foreman/runner/repo_facts.ex`.
- I did not run `launch.py worker` for each worker: it needs a live Herdr parent terminal and would start real agents.

## Foreman note (for t807)
Foreman's `RepoFacts.read` refuses to drive a repo whose `differences` has a note on a stage no agent works (select, publish, merge-approval, integrate, close-out), or a note that is not a single line. All three skills notes are on `build` and are one line, so they pass. A future note on another stage would silently drop skills back to watch.

## Scope
`scripts/check_factory.py`, its test and `.factory/imports/house.yaml` are in scope. `skills/dispatch/scripts/repo_factory.py` and its test are outside the brief's allowed list. I changed them because Done-when requires `repo_factory.py` to print the key. The change adds an optional `runner` field and prints it only when set, so existing output is unchanged.

## Review
- Standards: small change that follows existing patterns (frozenset keys, error strings), no abstraction added.
- Spec: both done-when checks hold, and the missing-key-means-watch behaviour is untouched.
- Risk: none for the wire format. The new `RepoFactory.runner` field has a default, so existing constructors still work.
- Unverified: after merge, whether foreman's runner takes the go queue with no coordinator live (needs 5 driven builds).

## Gate output
`gates feat/sk-xr6.104-runner-drive: ok` (HEAD 30bbf9ce). Exact `--gate` list is the 8 commands in the brief, in order.
