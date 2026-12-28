# sk-0kq.16 — Claude Max reserve

## Changed

- Complex builds use Claude Code Opus 5.5; when Max is reserved, Pi Astra is the first fallback. Dispatch skips Claude Code at 70% weekly usage or above, or if it cannot read a current account-wide weekly window. The check applies to starts, resumes and fix rounds; it does not interrupt an active turn or affect chats or coordinators.
- After three unclean fix rounds, Dispatch selects Claude Code Fable 5.2. If the previous terminal is still idle, Dispatch refuses the handoff, prints the stop and retry commands, and does not touch the terminal. After it exits, the round starts a new session in the same worktree and Herdr space with the same commits. The ordinary fallback order and Sol-to-Astra step at fix round two are unchanged.
- At the coordinator’s request, changed the visible review-and-try-it-skipped `reported` row to `source: world`. The factory checker rejects any event declared with more than one source, including in grouped event lists. No stage edges changed.

## Evidence

- The launch CLI tests cover 69% → Claude Opus, 70% → Pi Astra with reset time and reason, and a failed, stale or expired reading → skip Claude. They also cover a stopped Claude build resuming on Astra, a working terminal being left alone, an idle terminal getting exact stop/retry commands without changing `loop.md`, and the next round launching Fable without losing the prior commit.
- `python3 skills/dispatch/scripts/launch.py model show` printed `Complex: claude:claude-opus-5-5, fallback openai-codex/gpt-6.3-astra`, `Stuck review: claude:claude-fable-5-2 after 3 fix rounds`, and `Claude Max reserve: skip Claude Code builds at 70% weekly used or above`.
- Real `omarchy-agent-usage-claude --limits-only` output (account details omitted): `tierLabel: Max 20x`, `limitsStale: false`, `limitsFetchedAt: 1798420827345`. `Weekly (7-day)` reported `percent: 0.26`; the separate `Fable Weekly` bucket reported `0.05`. Both reported `resetsAt: 2026-12-31T07:00:00+00:00`.
- Red checks: the old CLI started Pi Anthropic Opus instead of Claude Code at 69%; mutating `>=` to `>` started Claude Opus at 70%; the old factory checker accepted mixed `world`/`agent` sources with exit 0. The restored/corrected code passed the same checks. The stage verifier checked 918 distinct states without faults and 3,456 with one fault; none broke a rule.

## Review notes

- **Standards:** No open Critical or Important findings. Kept the Max probe at model admission, with no persistent reserve flag or new lifecycle states. The first full run found an old restart diagnostic had changed and a runner test fixture still pinned the former Pi Opus. Restored the diagnostic and updated the fixture without changing runner worker selection code; the final full suites passed.
- **Spec:** No open findings. The CLI tests cover the requested choices and the coordinator-approved manual handoff. No coordinator/chat defaults, ordinary fallback ordering or stage edges changed.
- **Risk:** No open Critical or Important findings. Proof level 4: the CLI test uses a real Git worktree and verifies unchanged HEAD and worktree, a new Claude session, no send/kill to the old terminal, and the persisted harness/model pair. The checker regression verifies mixed sources are rejected without requiring an invalid graph. Model execution and billing were not tested with a paid model turn; the usage read was live, and launches used fake Herdr and model commands.

## Commits and gates

- `fa62e72941fd6e9bab0df52110803d8e1d427500` — Max reserve, Opus and Fable selection.
- `56af0a6bdeb69d809598f84895262ef82369db6f` — report event source and checker.
- `fb8d16a6fbf36012bdbc2f72a8615450296be3d4` — restart diagnostic and worker fixture; passing HEAD, clean worktree.

Ran from `~/dev/utils/skills` in Herdr terminal `t104c`:

```sh
nice -n 19 env TMPDIR=/var/tmp python3 "$HOME/dev/utils/skills/skills/dispatch/scripts/closeout.py" gate sk-0kq.16 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Exit 0: `check_gate sk-0kq.16: ok` and `gates feat/sk-0kq.16-max-reserve: ok`. All eight commands recorded exit 0 in `~/dev/utils/skills/builds/sk-0kq.16/gates.json`. Gate terminals `t1037` (stopped for the requested scope addition), `t1045` (failed before the diagnostic and fixture fixes), and `t104c` (passed) have all exited. No test agents or previews were started.

**Remaining:** Coordinator publication and owner approval. Tell Foreman’s coordinator to update its factory pin after merge.
