# sk-0kq.18 — Jev starting models

## Changed

- `skills/dispatch/scripts/launch.py`: `go` and `prepare` without `--model`, `--complex`, or `--self` read the primary ticket's effective pick from `docket capacity --json`. Haiku → Luna, Sonnet → Sol, Opus → Astra. A Jev score needs confidence ≥ 0.55, and a Docket model override takes precedence. The loop records the pick and confidence/version or the override reason. A split `start` retains the prepared selection subject to the existing factory limit fallback. Restart policy is unchanged.
- `skills/dispatch/models.md` documents the mapping. Launch tests cover the mapping, precedence, missing/bad scores, split start, and limit fallback. The Docket source audit explicitly checks `scores` as an optional read; the runtime contract is unchanged.

## Evidence

- RED: `python3 skills/dispatch/scripts/test_launch.py LaunchTest.test_go_starts_on_luna_for_jev_haiku` failed because `go` launched the factory Haiku instead of Luna. The Astra test then failed on the missing `Model reason` line before that line was added. GREEN: 14 focused CLI cases passed, including a score exactly at 0.55.
- First full gate attempt (terminal `t8fj`, HEAD `88136d94`) failed only in `test_docket_contract.ContractSource.test_declares_fields_read_by_board_and_launcher`: the audit equated all reads with required fields. Confirmed installed Docket omits `scores` from its required contract, kept the runtime declaration unchanged, and updated the audit. All 10 contract tests and the three focused no-score/split-start/limit cases passed after that adjustment. The failed gate output is retained at `~/dev/utils/skills/builds/sk-0kq.18/gate-fail-1.log`.
- `docket check` in the main checkout reported `valid: true` with pre-existing backlog warnings. `git diff --check` passed and the worktree is clean.

## Review findings

- **Standards — Ready.** The optional wire lookup is bounded and validated at the boundary. Model selection uses a small tier map and the existing launch model machinery; it adds no lifecycle state transitions. No open findings.
- **Spec — Ready.** Three GPT tiers, the Astra reason, the confidence cutoff, explicit precedence and unscored factory behavior are all exercised at `go`/`prepare`. The factory, Docket, loop-record code and closeout code were not changed. No open findings.
- **Risk — Ready.** Fixed the important wire-contract audit mismatch described above. The load-bearing checks ran the CLI with a legacy no-`scores` payload, with a score removed between `prepare` and `start`, and with a prepared Astra subsequently limited. These proved optional scores do not become admission requirements, the prepared pin survives split start, and the factory fallback list still wins on a limit. No open findings. Sibling branches were not merged or tested together.

## Commits and final gate

- `88136d9421bf8e25f58e14a12889ac4e11f03f89` — select starting build models using Jev scores.
- `368de11ba22d71a74d6d87117ffb325c1035b454` — retain an optional `scores` field in the audit. **Passing HEAD.**

Ran from `~/dev/utils/skills` in terminal `t8g6` (`closeout.py` ran each check inside the build worktree):

```sh
nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.18 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

`hc wait t8g6`: exit 0. Output: `check_gate sk-0kq.18: ok` and `gates feat/sk-0kq.18-jev-model: ok`. All eight exit codes are 0 in `~/dev/utils/skills/builds/sk-0kq.18/gates.json`. No test-agent terminals were started.

## Remaining

Skills' Jev opt-in is owner-managed and was not changed. The live subscription/model startup was not exercised: the fake Docket and Herdr integration tests assert the actual launch arguments and loop record, and the score shape was checked against live read-only Docket output from the Docket checkout. No browser work or preview was required.
