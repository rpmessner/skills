# sk-ax0.12 — harness package

Passing HEAD: `64eb5248a54e6e91601433ab2e9945e7b6b28320` on `refactor/sk-ax0.12-harness-package`. Clean worktree.

- `3dc6e3761068e708f4aa764a7264dde43a4af6f6` — `git mv` of `model_fallback.py` into `skills/dispatch/scripts/harness/`, 100% rename.
- `1195ac2b9ab508eeb264f9fcccbc10a16218238d` — extracted harness runtime, worker selection, guards, command construction, input and session lookup; adjusted relative paths and imports. CLI, stages and loop orchestration stay in `launch.py`. Used a coordinator-approved one-off Python line-range mover in scratch, not committed. Per coordinator, harness tests remain top-level for nonrecursive discovery, with imports and patch targets following the move. The hc contract test also scans `harness/*.py`.
- `64eb5248a54e6e91601433ab2e9945e7b6b28320` — retained the `claude_session_id` import in `launch.py` for closeout's runpy lookup.

## Evidence

- Baseline: 375 launch, 26 model fallback, 16 Codex, 9 Claude and 1 harness question tests passed (427). After extraction, 58 focused tests including the hc contract passed; final full suites passed on both Pythons.
- `python3 skills/dispatch/scripts/launch.py model show` matched main, normalizing only the checkout root in Source. `recheck.py --help` ran. A probe confirmed all four callers load the same fallback module and resolve the worktree factory. The hc scanner found the identical multiset of 69 dispatch Python call variants before and after.
- `git diff --check` and main-checkout `docket check` exited 0. No live provider sessions were started.

## Review against a30f996be55d7fa9d443768cdd4544420ce6c594

**Standards — ready.** No open findings. Same AST for all 30 moved functions and for the extracted guard, start and resume blocks before their new returns. No new state transitions.

**Spec — ready.** No open findings. Preserved test discovery and the worker fallback rules. No `factory_step` calls or `FACTORY_STEPS` moved. The referenced order question wasn't present in the main checkout's questions folder; the audit notes and brief supplied the row 6 prerequisites.

**Risk — ready after fix.** The first full gate at `1195ac2b` exposed 73 closeout failures: `closeout.py:2483` indexes the launch namespace by string. Restored the name via import; all 19 closeout lookup keys resolved, three previously failing retirement tests passed, then the entire gate passed. No open findings. No merge attempted; when integrating sk-0kq.13, `valid_agy_spec` now lives in `harness/runtime.py` and paths there are one level deeper. Live provider behavior beyond tests was not exercised.

## Final gate

`closeout.py gate sk-ax0.12 --gate-timeout 5400` from `~/dev/utils/skills`, recorded in `~/dev/utils/skills/builds/sk-ax0.12/gates.json`. All eight exits 0, in order:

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

```
check_gate sk-ax0.12: ok
gates refactor/sk-ax0.12-harness-package: ok
```

Gate terminals `t89k` (first run) and `t89w` (final run) exited. No test-agent terminals. Remaining: coordinator publication only.
