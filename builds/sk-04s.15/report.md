# sk-04s.15 — Docket model defaults

## Changed

- `skills/dispatch/scripts/launch.py`: ordinary unpinned builds use Docket's resolved `next.builds.model.id`. Start reads it again after preparation; no second provider or limit filter is applied to that result. If Docket has no usable answer, the existing factory path still decides whether to start or refuse.
- `skills/dispatch/scripts/coordinator-start`: new project and global coordinators, owner chats, and issue chats use their respective resolved defaults. Explicit options and existing or resumed sessions keep their previous behavior.
- Pins, complex slices, running-build fallback, ordinary fix rounds, stuck-review and step-up rules stay on their existing paths. `skills/dispatch/models.md` documents the source and fallback.

Commit: `074eff43787f5931835d5048d7a49cb0bbec4f26` on `feat/sk-04s.15-model-defaults`. Base: `de83781e4eac77ef8a3237db87fcc8b3f8291e67`. Worktree clean.

## Evidence

- Red before implementation: `python3 -m unittest test_launch.LaunchTest.test_go_uses_resolved_docket_build_model_without_filtering_again` refused because Pi listed no Anthropic models, instead of starting on Docket's Sol. `python3 -m unittest test_coordinator_start.CoordinatorStartTest.test_new_issue_chat_uses_its_resolved_model` started Claude without the requested Sonnet pin. Both commands ran from `skills/dispatch/scripts` and passed after the changes.
- Fake-Docket CLI tests cover all four resolved roles, a changed default between prepare and start, no double filtering, no-answer success and refusal, null, unknown command, nonzero exit with otherwise valid JSON, malformed JSON, unsupported version, pins, complex slices and existing round policies. An additional test covers adoption from a `--self` worktree, and another covers restart of an unpinned build after a failed start.
- Read-only live check from `~/dev/utils/skills`: `docket model-defaults show --json` returned version `1` in about 1.9 seconds. All four entries were `available`: `builds=openai-codex/gpt-6.2-sol`, `coordinators=claude:claude-opus-5-5`, `owner_chat=claude:claude-opus-5-5`, `issue_chat=claude:claude-sonnet-5-5`. No live launch or settings write was performed.
- `docket check` in the main checkout reported `valid: true`, no errors, and unrelated repo warnings. `git diff --check` against the base was clean.

## Review notes

- **Standards — ready.** Read the branch diff against the brief's base and the repo's rules. No Critical or Important findings. The small readers keep their role parsing and deadlines local to each launcher; no lifecycle transition or external setting writer was added. Declined to judge untouched factory and harness policy.
- **Spec — ready.** Defaults are read from `next`, not `saved`, and only at the baseline. Fixed an initial review gap by recording a re-read model change for adopted worktrees and adding a regression test that checks both launch argv and the loop pin. No open findings. Declined to judge Docket's resolver internals beyond the published wire contract.
- **Risk — ready.** Load-bearing fact: unrecognized or unavailable replies still take the previous path, while a valid resolved ID is not passed through a second availability filter. The CLI tests exercise both cases with a fake executable (proof level 4). Reads are bounded; a slow Docket lookup can fall back to the legacy default. Live launcher startup and provider latency under load were not tested. No Critical or Important findings.

## Final gate

Ran once in Herdr terminal `t987`, with `ticket=sk-04s.15` and `scratch=1`. `hc wait t987` returned exit `0`. Output:

```text
check_gate sk-04s.15: ok
gates feat/sk-04s.15-model-defaults: ok
```

Exact gate list, in order (all exit `0`, recorded in `~/dev/utils/skills/builds/sk-04s.15/gates.json` for HEAD `074eff43787f5931835d5048d7a49cb0bbec4f26`):

```sh
(cd ~/dev/utils/skills && TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.15 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts')
```

No browser preview or test-agent terminals. No remaining implementation work; publication belongs to the coordinator.
