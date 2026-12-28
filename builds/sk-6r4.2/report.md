# sk-6r4.2 — Document-only gates

Commit: `b6ad447cccd83dd23c17a7cdb4ba2bb96f9674bb` on `feat/sk-6r4.2-docs-only-gates`, based on `c584dd9c7cc887d00987d4f1a86e8efc8c7351ca`. Worktree clean. Nothing pushed.

## What changed

- `gate`, `publish` and `regate` select document checks only when the entire PR diff matches the base commit’s `[document_gates]` policy. The policy can exclude fixtures. No policy, an empty diff, or any non-document path keeps the full ordered checks. Build reports do not select checks.
- A short pass records `docs_only: true` and the checks that actually ran in `gates`. `full_gates` preserves the fallback plan for a later regate or combined queue. Owner approval, pinned head and current-base checks are unchanged.
- `.agents/closeout.toml` opts skills in for Markdown in `tickets/`, `docs/`, `notes/`, `research/` and `builds/` and runs `python3 scripts/check.py`. Catalog, skills, settings and executable source paths are outside that declaration. The close-out guide documents the declaration, fallback and receipt.

## Evidence

- CLI regression tests with local Git and the existing fakes cover the short pass and receipt, a one-line product change, no declaration, an excluded Markdown fixture, publish copying an excluded file after a full pass, base-only code in the PR diff, and regate reselecting from the new base while retaining the full plan. A report claiming the opposite does not affect selection. A config with only document gates still has nothing to install.
- RED: the initial standalone gate test recorded `['full']` instead of `['docs']`; publish then reran an eligible pass (`['docs', 'docs']` instead of `['docs']`); regate initially omitted the document-only receipt marker; install initially refused a document-only config. GREEN: `nice -n 19 python3 -m unittest discover -s skills/dispatch/scripts -p test_closeout.py -k document -k test_one_code_line -k test_gate_ignores_code -k test_regate_reclassifies` ran 20 tests, all passing.
- The focused merge-approval `ExactGates` model checked 79 cases without a break. Removing the new receipt validation produced four breaks. The full merge-approval checker passed in the final gate. Per coordinator direction, the duplicate standalone full checker and all-mutants run were stopped; the newly added mutant was exercised in the focused run.
- `docket check` in the ticket checkout reported valid, zero errors, with existing tracker warnings. `git diff --check` passed.

## Review notes

- **Standards — Ready.** Config and receipt validation stay at their read boundaries. Selection adds no lifecycle states or gate execution changes. No open findings.
- **Spec — Ready.** Tests exercise the declaration and its absence, excluded test inputs, fresh base selection independent of the report, and the short-pass receipt. No open findings.
- **Risk — Ready.** A receipt never treats `full_gates` as executed. Publish cannot carry a short run to a different base, and reruns a cached full pass if its document commit copies an excluded fixture. Regate tests a detached merged tree and retains the PR head. The CLI tests and receipt model exercise those boundaries. Combined queue execution changed in the sibling ticket, not here; this change supplies the full plan through the existing receipt reader. No live PR or merge was attempted.

## Final gate

Ran from `~/dev/utils/skills` with `TMPDIR=/var/tmp`, the outer runner under `nice -n 19`, and `--gate-timeout 5400`. The target was `~/dev/utils/skills-worktrees/sk-6r4.2-docs-only-gates`. Ordered `--gate` commands, all exit 0:

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

`~/dev/utils/skills/builds/sk-6r4.2/gates.json` pins the passing head `b6ad447cccd83dd23c17a7cdb4ba2bb96f9674bb` and the brief’s base. This branch changes code and settings, so the receipt correctly records a full run. Terminal `t9x1` exited 0:

```text
check_gate sk-6r4.2: ok
gates feat/sk-6r4.2-docs-only-gates: ok
```

No fresh agent sessions were started. Standalone verifier terminal `t9wv` was stopped; final gate terminal `t9x1` finished. No implementation work remains. Coordinator owns publication and close-out.
