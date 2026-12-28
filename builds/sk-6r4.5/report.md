# sk-6r4.5 — Gate preflight

Commit: `97ffeca9962714985db5e2e6be202dfa01b14ee8` (`feat/sk-6r4.5-gate-preflight`). Clean worktree; not pushed.

## Changed

- `gate`, `publish`, and `regate` run the base commit’s `[gate_preflight].commands` in order under `nice -n 19` before launching the full gate. `regate` uses the merged trial tree. Failures leave `gate-fail-N.log`, do not reach the slot, and leave no passing receipt.
- Successful receipts list `preflight` separately from `gates`. A receipt is reused only if the preflight list also matches. Document-only runs skip preflight; undeclared projects retain their existing checks and receipt shape. Install ignores the new section. The slot helper, merge queue, and full gate commands are unchanged.
- Added the skills repo’s `python3 scripts/check.py` preflight and documented it in the launch instructions and brief template. This repo’s declaration becomes active when it is on the base.

## Evidence

- RED: `cd skills/dispatch/scripts && nice -n 19 python3 -m unittest test_closeout.CloseoutTest.test_failed_preflight_exits_without_asking_for_a_slot` printed `gate: position 2` and an admission timeout instead of `format-broken` before the implementation.
- GREEN: `cd skills/dispatch/scripts && nice -n 19 python3 -m unittest -k preflight test_closeout.CloseoutTest` ran 12 tests, all passing. Four more focused tests passed for brief rendering, no-declaration behavior, and the existing gate/regate stage-log lifecycle. `docket check` returned `valid: true`, no errors (existing tracker warnings).
- After commit, the following ran from the main checkout in Herdr terminal `t1051`:

```sh
cd ~/dev/utils/skills
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.5 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Exited 0. `~/dev/utils/skills/builds/sk-6r4.5/gates.json` pins the commit above, the brief’s base `03cb231e47213be7c738b73fec8695fcb15d24d2`, and all eight exits as 0 in order. Terminal output:

```text
check_gate sk-6r4.5: ok
gates feat/sk-6r4.5-gate-preflight: ok
```

No child test sessions. Gate terminal `t1051` has exited.

## Review notes

- **Standards — Ready.** No Critical or Important findings. Config validation stays at the read boundary, and preflight uses the existing command supervisor and failure logger. No new lifecycle state or supervisor protocol.
- **Spec — Ready.** No open findings. The slot fake verifies both directions: failures skip admission; success reaches admission and does not remove the duplicate checks from the full plan. Tests cover base vs. PR config, document-only selection, merged regate trees, and install compatibility. UI review not applicable.
- **Risk — Ready.** No open findings. Load-bearing fact: preflight cannot turn a failing full gate into a pass or replace main-gate evidence. CLI tests show separate receipt fields, unchanged full gate order, invalidation of an old pass after a new declaration, and removal of the prior receipt on failing regate (proof level 4). The real final gate used a base without the declaration, as intended; actual admission with preflight was exercised through the slot protocol fake, not the live shared queue.

Remaining: coordinator publication and merge review only.
