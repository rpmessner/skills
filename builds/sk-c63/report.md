# sk-c63 — Wait for the whole gate run

## Changed

`factory/workers/builder/worker.md:48` now tells builders to start the gate once, size one `hc wait` to the whole run, and give the Bash tool slightly more time. If a harness cap forces shorter waits, use its maximum and report the cap. Handle messages before waiting again on the same terminal. Read the gate log after exit, or between waits only after a timeout. No other lines or files changed; frontmatter is untouched.

Commit: `beaeb50853e10dceb335bf2e227aaa0d6dd2154f` (base `02e6a90ae441b3423c57cbafc8d053ae34b86ad5`).

## Evidence

- **Baseline:** The ticket measured 1,027 waits totaling 44 hours across 79 Pi builds on December 27. Most used the 180-second default even though a gate takes 14–40 minutes. The edit replaces the implicit default with a concrete timeout recipe. No fresh model pressure-test sessions were run; this build used the measured baseline and the real gate as its after check.
- **Child exit:** `hc run --bg --no-notify --label ticket=sk-c63 --label scratch=1 --name sk-c63-exit bash -c 'date +%s; sleep 20; date +%s; exit 17'` launched `t9y8`. `time hc wait t9y8 --timeout 60` with Pi Bash timeout 65 seconds blocked for 18.056 seconds, then returned `reason: exit`, `ended: true`, `exit_code: 17`. The child printed timestamps 20 seconds apart and exited normally.
- **Message wake:** `hc run --bg --no-notify --label ticket=sk-c63 --label scratch=1 --name sk-c63-message sleep 180` launched `t9y9`. The coordinator sent `hc send t9y7 'probe 2: coordinator message 8s into the wait'`. `time hc wait t9y9 --timeout 120` with Pi Bash timeout 125 seconds returned after 14.650 seconds with `reason: message`, `from: t82n`, `ended: false`; the message appeared as the next input. That proves an in-flight wake, not just a queued message (the first probe also verified queued delivery). Stopped `t9y9` with `hc kill t9y9` afterward.
- **Pi Bash ceiling:** A short `printf` accepted tool timeout values of 600.001, 5460, 86400 and 2147483.647 seconds. At 2147484 it rejected the call: `Invalid timeout: maximum is 2147483.647 seconds`. The final gate exercised a real 5520-second tool timeout, not just argument acceptance.
- **Claude Code Bash ceiling:** The coordinator ran `printf "timeout probe\n"` with foreground Bash `timeout=600000` and `timeout=600001` (ms); both printed `timeout probe`, so a value above the documented 600000 ms ceiling is not rejected at the boundary. The rule uses the documented foreground cap; a short command does not measure whether the larger value is clamped at runtime. Claude Code's installed tool text identifies `BASH_MAX_TIMEOUT_MS` as an owner override.
- `git diff --check` passed, the build worktree is clean, and `docket check` in the main checkout returned `valid: true`, no errors (existing warnings).

## Review notes

- **Standards — Ready.** One scoped prose hunk, no frontmatter changes, duplicated dispatch rule, or unrelated edits. No findings. Declined to judge sibling publish-wait wording: a separate ticket owns it.
- **Spec — Ready.** The rule covers the whole run, harness cap, message wake, and when to inspect logs. The real gate took one wait. No findings. Declined to judge the next three builds: the brief assigns that measurement to the coordinator after merge.
- **Risk — Ready.** No executable, persisted, or wire-format change. The load-bearing fact is that increasing the timeout doesn't suppress early exit or an incoming coordinator message; both were observed with the installed Herdr. The cap fallback keeps `hc wait` below the tool timeout and retains the same gate terminal. No findings. Claude Code's runtime clamping was not measured; the rule conservatively uses its documented foreground ceiling.

## Final gate

From `~/dev/utils/skills`, launched once under `hc run --bg --no-notify --label ticket=sk-c63 --label scratch=1 --name sk-c63-gate` with this command:

```sh
env TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-c63 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

One `time hc wait t9yc --timeout 5460` call with Pi Bash timeout 5520 seconds returned `reason: exit`, `ended: true`, `exit_code: 0` after **28m35.274s**. No log reads between waits. Final terminal output:

```text
check_gate sk-c63: ok
gates feat/sk-c63-one-gate-wait: ok
```

`~/dev/utils/skills/builds/sk-c63/gates.json` records all eight commands in order, each with exit 0 at HEAD `beaeb50853e10dceb335bf2e227aaa0d6dd2154f`. Herdr terminals for coordinator removal: `t9y8` (exit probe, exited), `t9y9` (message probe, killed), `t9yc` (gate, exited). No preview or interactive test sessions started.

## Remaining

Coordinator: compare wait counts on the next three builds after merge. No browser checks apply.
