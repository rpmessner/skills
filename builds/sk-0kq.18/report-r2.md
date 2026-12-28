# sk-0kq.18 round 2 — reconcile Jev with Docket defaults

## Changed

Merged cached `origin/main` at `97cb0fd6086c79b64ff79ce9b594e14e9e630be3` into the build branch. The resolved startup order is explicit `--model`, `--complex`, a Docket ticket override, a confident Jev pick (≥ 0.55), Docket's resolved build default, then the factory builder. The ticket selection keeps its `Model policy: jev` and `Model reason` lines. Unscored builds keep main's `Model policy: default` and its behavior of rereading the Docket default at `start`. Both policy paragraphs remain in `skills/dispatch/models.md`. No manual changes to factory, closeout, Docket, or loop-record code.

## Evidence and review

- **RED:** With main's prepare selection and a confident Jev Haiku score plus a Docket Sol default, `LaunchTest.test_go_prefers_confident_jev_haiku_over_docket_default` launched Sol instead of Luna. The no-score counterpart already passed.
- **GREEN:** 12 focused CLI tests and all 10 Docket contract tests passed. The fixtures check precedence, both loop records, no local re-filtering of Docket's resolved default, pinned Jev behavior between `prepare` and `start`, restart baseline, and factory limit fallback. `git diff --check origin/main...HEAD` was clean. The commit-time `docket check` reported `valid: true` with unrelated backlog warnings.
- **Standards — Ready:** merge resolution keeps the optional lookups separate from admission and shares the existing limit resolver. No findings open.
- **Spec — Ready:** both startup defaults are retained in the required order; split-start and limit behavior are covered. No findings open.
- **Risk — Ready:** exercised conflicting inputs through `go`, and changed the available Docket default between `prepare` and `start` to prove it does not replace a recorded ticket pick. No findings open. No live model launch or Skills Jev opt-in check; both were outside this round.

## Commit and final gate

Passing HEAD: `691b4f681b976e7401dd56c7e9c7fa138da0f7d0`. The worktree is clean. No test-agent terminals were started.

Ran from `~/dev/utils/skills` in Herdr terminal `t101x`; the runner executed the checks in the worktree:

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

`hc wait t101x`: exit 0. Output: `check_gate sk-0kq.18: ok` and `gates feat/sk-0kq.18-jev-model: ok`. All eight exit codes are 0 in `~/dev/utils/skills/builds/sk-0kq.18/gates.json`.

## Remaining

Coordinator publication. Concurrent sibling branches were not combined; Skills Jev opt-in remains owner-managed.
