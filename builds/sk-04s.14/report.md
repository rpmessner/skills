# sk-04s.14: stage_rules treats a docket answer in another version as no answer

## Summary

`launch.py` `stage_rules` now reads the top-level `version` of `docket repo rules --json`. Any version other than the integer 1 returns `None`, the same as an unreadable answer. `closeout.review_skip` already routes `None` to the older review routing, which keeps review, so a future docket format can no longer silently skip review. Version 1 behaves as before.

Tickets: sk-04s.14

```text
stage_rules(ticket)
  run docket repo rules --json
  verdict = parse stdout
  if verdict is not a dict, or version is not int 1      <- new: return None
  answer = verdict['answer']
  ...
```

Diff is limited to `stage_rules` and one new test. Commit: `f75ff289`.

## Evidence

**Red, then green.** The new test `test_unknown_rules_version_keeps_review_even_when_its_answer_says_never` (in `skills/dispatch/scripts/test_closeout.py`) answers version 2 with review set to `never`.

- Before the fix: publish skipped review (`event x-1: skipped at build`, `stage x-1: build -> publish`) and the test failed with exit 0 where it expected exit 1.
- After the fix: `python3 -m unittest test_closeout -k rules` runs 3 tests, OK.

**Real docket shape.** `docket repo rules sk-04s.14 --json` returns top-level `"version":1` with `answer` and its stages, so real version 1 answers still route as before.

**Gates.** Recorded with `closeout.py gate sk-04s.14 --gate-timeout 5400`, run from `~/dev/utils/skills`, one `--gate` per command, in brief order:

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Passing HEAD: `f75ff289`. Final gate output: `check_gate sk-04s.14: ok`, `gates fix/sk-04s.14-rules-version: ok`, `GATE_EXIT=0`. Terminal `t8bg` (run 2, rerun at the same HEAD). Run 1 in `t89r` printed `GATE_EXIT=1`; its terminal metadata reports `exit_code: 0` because that is the wrapper's status, not the gate's, so read `GATE_EXIT` from the log, not the metadata. Both terminals have finished, and I left them as they are.

**Flaky first gate run.** Run 1 (`t89r`) failed at gate 5 with 37 ERRORs: 35 in `test_launch.LaunchTest` and 2 in `test_loop_record.LoopRecordCliTest`. The log printed only test names, no tracebacks. The machine was running several other gates at the time. I ran those 37 tests alone (`Ran 37 tests ... OK`), ran the full dispatch suite directly at the same HEAD (`Ran 1334 tests in 924.9s across 28 modules in 34 processes`, exit 0), and then reran the whole gate at the same HEAD (run 2, pass). `stage_rules` is only called from `closeout.review_skip`, so the launch tests don't reach the changed code. I did not identify the cause of the load-time ERRORs; the gate output only listed names, not tracebacks.

**Try it:** none. Nothing a user sees changes (Design: none, Visual change: No), so no preview or browser checks.

## Merge Danger

**Door:** two-way. The change is one function's version check plus one test. Reverting restores the old acceptance of any version.

**Blast radius:** dispatch publish routing only, and only for docket answers whose top-level version is not 1. Version 1 answers, which is what docket emits today, are unchanged.

## Review notes

Diff reviewed by me in this session against base `a30f996b`. Subagents not used.

- **Standards:** the check mirrors sk-04s.10's `review_applies_at_pull`: `type(...) is not int` (so a boolean `true` is rejected), and the non-dict guard means `verdict.get` cannot raise. Docstring updated to name the version rule. Comment states the fail-closed intent. No open findings.
- **Spec:** matches sk-04s.14 "How to check": version 2 with review `never` requires review (covered by the new test). Version 1 unchanged (existing `test_review_set_to_never_is_logged_as_skipped_by_settings_not_passed` and the unreadable/garbled tests still pass). No open findings.
- **Risk (wire format):** the code now depends on top-level `version` in `docket repo rules --json`. Verified against the live docket binary: it emits `"version":1`. If docket changes its version number, this change makes review run (fail closed), which is the intended outcome. No open findings.
- **Unverified:** the cause of the load-time ERRORs in run 1 (see Evidence). The rerun and the direct run both passed, but I did not prove the flake's root cause.

Scope check: `stage_rules` and its test only, per the brief. sk-04s.10's `review_applies_at_pull` is not present on this branch and was not touched.
