# sk-xr6.121 — Slot grant observations

Commit: `85daf790293af8debf2aa0a162fed2b9d2ff3441`. The worktree is clean. No push or PR from this session.

## Changed

- `go-state.py --grants` records `read` once per returned grant per invocation, after scope filtering. Background reads and board failures do not record a read.
- `launch.py` records `launch-attempted` when an existing read identifies a matching live grant. A preflight refusal after that point, or a refused redemption, also records `launch-refused`. A successful redemption does not record a refusal, even if the launcher cannot use its receipt. A missing, expired, or wrong-job grant is not attributed an attempt. The command still reports the original refusal on stderr.
- `docket_contract.py` treats `slot notice` as optional. Installed Docket's unknown-command reply is silent; other notice failures warn at most once per invocation without replacing the wake or launch result. `go-queue.md` documents the report. Docket, not Dispatch, routes the notices and owns `delivered`, `refused`, `failed`, `not-routed`, and `uncertain`.

## Evidence

- TDD RED: `test_records_each_returned_grant_once_per_read`, `test_refused_redemption_then_retry_records_each_observation_for_the_grant`, and the `start`/`go` provider-refusal tests failed with missing observations (`[]` where grant-linked events were expected). GREEN: 11 focused CLI tests passed, including no read on background/failed/scoped-out reads, legacy fallback, one warning on real notice error, refusal then retry, exact step-up matching, and no added capacity read on provider refusal. Full suites are below. Slots reference: five deterministic lookups found the report, routing owner, and three event definitions.
- Built Docket main `44abba5bde0587149783dcddf11e50bf8b1cd94c` using `cargo build --offline --locked -p docket-cli --bin docket` in `/var/tmp/sk-xr6.121/`, with a scratch target and four jobs. `PYTHONPATH=skills/dispatch/scripts python3 /var/tmp/sk-xr6.121/probe.py` ran the Dispatch CLIs against existing ticket, capacity, redemption, and Herdr fakes, forwarding `slot notice` to the real candidate. Candidate `docket capacity report --json` returned grant `42` with `read`, `read`, `launch-attempted`, `launch-refused`, `launch-attempted`, in order. Grant `43` was seeded but never read and had no notice row. Output: `/var/tmp/sk-xr6.121/probe-result.json`. The scratch checkout, target and home were removed; the installed binary was not changed. Real issuance and redemption were not part of this probe.

## Review findings

- **Standards — Ready.** Reviewed against `97cb0fd6086c79b64ff79ce9b594e14e9e630be3`. One optional-command adapter and one legacy error matcher; observations do not add states or transitions to the existing launch admission machine. Kept the optional fills probe from taking over normal launch error handling. No open Critical or Important findings.
- **Spec — Ready within the confirmed boundary.** No extra `capacity` reads, no expiry or admission changes, and no round job-family guess. The earlier redemption-only instrumentation missed provider refusal with a known grant; the CLI tests now cover the expanded boundary. Out of scope: Docket routing and failures before Dispatch knows a matching grant (below).
- **Risk — Ready.** The safety fact is that observations do not grant, consume, or return slots; they only append through the optional Docket command. Verified by CLI tests for first refusal and retry, warning without overwriting the original failure, exact job matching, unchanged capacity reads, and the candidate report (proof level 4). Notice subprocesses have a five-second timeout each. As with other best-effort records, a hard process kill can leave only an attempt. This does not change the existing redemption receipt or reconciliation rules.

## Remaining gap

A refusal before the launcher has a matching live grant cannot be tied to one without another Docket API. Examples: `start` with an unfilled brief; a `round` that rejects an invalid or limited model before it reads capacity or determines the exact job; a failure before a usable capacity snapshot. Do not add a ranking read for these: `docket capacity` can issue grants or lift a project pause. Follow-up `docket-nwi.70` proposes the read-only `docket slot show <ticket> [--job J] --json` lookup and is waiting on owner Go.

## Final gates

Herdr `t1030` exited 0: `check_gate sk-xr6.121: ok` and `gates feat/sk-xr6.121-grant-notices: ok`. `~/dev/utils/skills/builds/sk-xr6.121/gates.json` records all eight exit codes as 0 at HEAD `85daf790293af8debf2aa0a162fed2b9d2ff3441`. `docket check` in the main checkout also returned `valid: true` with unrelated ticket warnings.

```sh
cd ~/dev/utils/skills
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.121 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Scratch terminals `t102n` (candidate build) and `t1030` (gate) have exited. No fresh agent or preview terminals were started.
