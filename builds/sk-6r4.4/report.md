# sk-6r4.4 build report

## Changed

- `queue` and `queue --gate` skip approved PRs with missing or invalid receipts, a missing or mismatched origin ref, or a held publish/gate lock. The skip line names the ticket, PR, head and reason. Other approved PRs still run in approval order.
- `merge_queue.QUEUE` now declares the readiness and skip transitions. The verification guide shows that model and distinguishes discovery coverage from the unchanged `queue --next` model. Approval, batch checks, bisection and handoff logic were not changed.
- Commit `a1f17694028555e51441fbb1a04411e7e379db4e`; clean build worktree.

## Evidence

- RED at the real CLI with a fake forge and bare origin: `cd skills/dispatch/scripts && python3 -m unittest test_closeout.CloseoutTest.test_queue_gates_survivors_together_when_an_approved_pr_has_no_receipt` exited 1: `2 != 0 : refused at queue None: missing gates`. The same test passed after the discovery-only fix. The origin-behind and held-lock tests also failed before their respective fixes and passed afterward.
- `cd skills/dispatch/scripts && nice -n 19 python3 -m unittest -k queue test_closeout.CloseoutTest`: 26 tests, OK. Coverage includes plain listing without running gates, the two-survivor combined gate and pinned handoff, an older receipt, a behind or missing tracking ref, an idle vs. held lock, the unchanged all-ready flow, and `--next` refusing a lost receipt. The origin test also passed after the explicit missing-ref assertion was added.
- `docket check` in the main checkout returned `valid: true`, no errors, and unrelated ticket warnings. `git diff --check` passed against the brief's base.

## Review notes

- **Standards — Ready.** Readiness and printing are driven by table effects, with transition and diagram checks. Python 3.9 compatibility passed. No open findings.
- **Spec — Ready.** The requested discovery causes and all-ready case are covered at the CLI. Skipped PRs are absent from the real trial tree and the output offers only the first survivor. Approval rules, batch handling and handoff are out of scope for changes. No open findings.
- **Risk — Ready.** The load-bearing fact is that readiness skips happen only in initial discovery; losing a receipt on an already-checked entry still refuses before printing another merge. Proven by the CLI test that removes and restores a checked receipt (level 4). Lock detection is a nonblocking probe of existing lock files, not a reservation against future publishes. No receipt or handoff format changed. No open findings; no live forge run was performed.

## Final gate

One run from `~/dev/utils/skills`, terminal `t104z` (exited 0). No child test sessions. Output: `check_gate sk-6r4.4: ok` and `gates fix/sk-6r4.4-queue-skip-unready: ok`. `~/dev/utils/skills/builds/sk-6r4.4/gates.json` records all eight commands at exit 0, in this order, for HEAD `a1f17694028555e51441fbb1a04411e7e379db4e`:

```sh
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.4 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

No build work remains. Publication and ticket close-out remain with the coordinator.
