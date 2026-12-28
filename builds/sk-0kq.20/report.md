# sk-0kq.20 build report

## What changed

`skills/dispatch/scripts/launch.py` checks both the provider and model columns from Pi's catalog. `go --model openai-codex/gpt-6.2-luna` now exits 2 before preparing the worktree and suggests listed names, including `openai-codex/gpt-6-luna`. A listed model still launches. A failed catalog command still warns and skips the check. Unqualified names, Codex, agy, fallback and `available_model` are unchanged.

## Evidence

- RED: `python3 skills/dispatch/scripts/test_launch.py LaunchTest.test_go_refuses_unlisted_pi_model_before_prepare` expected exit 2 but got exit 0 and `Preparing worktree` on the original code. The test passed after the fix. The fixture puts the exact model under another provider and a longer model name under the requested provider so neither can satisfy the match.
- Seven focused launch tests passed, covering the four ticket cases, an absent provider, a model whose first two columns match the header, and a round that keeps its existing model. Two affected closeout tests passed after replacing placeholder catalog rows in their fixture. The final full suites include all of these tests.
- I called `launch.check_provider` against the installed `pi --list-models` command. It accepted `openai-codex/gpt-6-luna` and refused the typo with this message: `pi lists no model openai-codex/gpt-6.2-luna; try openai-codex/gpt-6-luna, openai-codex/gpt-5.6-luna, openai-codex/gpt-6.2-sol`. This probe did not start an agent session.

## Review notes

Reviewed against `c584dd9c7cc887d00987d4f1a86e8efc8c7351ca`.

- **Standards:** Ready. Production code stays in the existing check and uses the standard library. The preliminary full suite exposed outdated test catalogs; the fixtures now list the models their scenarios use. No open findings.
- **Spec:** Ready. The first implementation skipped any row whose first two columns were `provider model`. A failing regression confirmed that this could reject a real row, so the check now distinguishes the header by its `context` column too. All four requested cases are covered at the `go` entry point. No open findings.
- **Risk:** Ready. The load-bearing fact is that the installed Pi command supplies the exact pair in its first two columns. The real-catalog probe above proves it with running code (level 4). The CLI tests independently guard fail-open behavior on listing failure. No persistence, config, or concurrency changes. No open findings.

## Commits and remaining work

- `c22c95bc8a5f8097e5197c0bbc640f55c7b9e914` Validate qualified Pi models before launch.
- `b6433ae9f18ccca3678bfd10313b5b1c6a4b7262` Distinguish the Pi catalog header from model rows.

No remaining build work. No browser or interactive Pi session was required. Finished Herdr command terminals: `t9v4` (preliminary suite), `t9w2` (final gate).

## Final gate

Ran from `~/dev/utils/skills` with `TMPDIR=/var/tmp` and `nice -n 19`: `python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.20 --gate-timeout 5400`, with the following `--gate` arguments in order. All eight exited 0 on clean HEAD `b6433ae9f18ccca3678bfd10313b5b1c6a4b7262`. Receipt: `~/dev/utils/skills/builds/sk-0kq.20/gates.json`.

```text
python3 scripts/check.py
python3 .claude/skills/verify-factory-stage-log/check.py
python3 .claude/skills/verify-factory-stage-log/mutants.py
python3 .claude/skills/verify-merge-approval/check.py
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts
```

```text
check_gate sk-0kq.20: ok
gates fix/sk-0kq.20-pi-model-check: ok
```
