# sk-6r4.3: cancel gates when their build terminal closes

Commit `29bb3cfc3a1f49ba1b6f6f9a87036fa729184f02` on `fix/sk-6r4.3-cancel-gate`; worktree clean. Base `b2d82622692c00a87d766c42206ebcda2bd0a509`. All eight gates passed. No push or PR from this build.

## Changed

- `skills/dispatch/scripts/closeout.py` checks the controlling TTY during `gate`, even with redirected stdio. TTY loss feeds the existing supervisor's cancellation path as `SIGHUP`. The supervisor still owns process-group cleanup, escalation and Linux descendant reaping. Admission and execution deadlines are unchanged.
- `publish` and `regate` do not watch the TTY. They preserve an inherited `nohup` hangup ignore and still cancel on `SIGTERM` and `SIGINT`. `skills/dispatch/closeout.md` documents both modes.
- `skills/dispatch/scripts/test_closeout.py` covers a real PTY hangup outside the foreground group, in the queue and in a running check with a detached descendant. It also covers detached publish and regate. No changes to the slot helper, merge queue, factory or workers.

## Herdr reproduction

Used a scratch repo and a private `DOCKET_GATE_LOCK_DIR` with one slot. A shell launched `timeout 180 python3 …/closeout.py gate x-1 --gate 'exec python3 …/gate_slot.py -- sh -c …'` without `exec`-ing `timeout` itself. For the queued case, a separate terminal occupied the slot. Captured each tree with `ps -o pid,pgid,sid,ppid,tty,stat,cmd` before and after `hc kill`.

Before the fix, `hc kill` ended the terminal's shell but not the `timeout` group. The queued run's waiter lock and the running run's lane lock were both still held (`flock -n` returned 1). Both trees had lost their TTY and were still alive:

```text
terminal  pid      pgid     sid      ppid     command
queued    2041105  2041105  2041093  1489     timeout 180
          2041680  2041105  2041093  2041105  closeout.py gate
          2042681  2042681  2042681  2041680  _supervise_gate_admission
          2043355  2043355  2043355  2042681  gate_slot.py
running   2092748  2092748  2092735  1489     timeout 180
          2093233  2092748  2092735  2092748  closeout.py gate
          2094242  2094242  2094242  2093233  _supervise_gate_admission
          2094483  2094483  2094483  2094242  gate_slot.py
          2094542  2094483  2094483  2094483  sh -c …
          2094545  2094483  2094483  2094542  sleep 180
```

The foreground control, with `timeout` itself as the terminal leader, already cancelled before the fix. I cleaned up the leaked scratch trees by sending `SIGTERM` to the two recorded `closeout.py` PIDs only.

After the fix, the same nested launch left no `ps` rows for any captured PID after either kill. For the queued run (`t103w`; PIDs 3111007, 3111321, 3111946, 3112236), the next waiter (`t103x`) moved from position 2 to 1 while the original holder still held the lane. For the running run (`t103y`; PIDs 3160229, 3161980, 3164824, 3165146, 3165222, 3165227), a new `flock -n` on the lane succeeded after the kill.

All probe terminals finished: `t103g`, `t103h`, `t103j`, `t103k`, `t103m`, `t103q`, `t103r`, `t103s`, `t103v`, `t103w`, `t103x`, `t103y`. No child agent sessions.

## Regression evidence

From `skills/dispatch/scripts`, both `test_closeout.CloseoutTest.test_terminal_loss_releases_a_queued_gate` and `test_closeout.CloseoutTest.test_terminal_loss_releases_a_running_gate_tree` failed before the fix with `gate tree survived`. With hangup handling restored they passed. Both confirmed the lock was free, the cancelled run wrote no pass receipt, and a fresh gate succeeded. `test_closeout.CloseoutTest.test_detached_publish_gate_honors_nohup` and `test_closeout.CloseoutTest.test_detached_regate_honors_nohup` returned 129 when the `nohup` check was removed; with it, both passed, with passing receipts after a real `SIGHUP` during the check. The final focused run passed 7 tests, also covering live queue progress, timeout after an admission pipe closes and cleanup after caller `SIGKILL`. `docket check` returned `valid: true` with no errors and existing backlog warnings. `git diff --check` passed.

## Review findings

- **Standards — Ready.** No open Critical or Important findings. TTY loss uses the existing cancellation transition table. Kept the existing selector instead of replacing it with `select.poll`, which CPython can disable on macOS. No unrelated style cleanup.
- **Spec — Ready.** The PTY and Herdr runs cover the separate-group failure, both phases and actual queue/lane release. Detached coordinator checks pass. The unlocked waiter file may remain until the next queue scan; the successor advanced without waiting for the holder to exit.
- **Risk — Ready on Linux.** The TTY belongs to the CLI and is not inherited by the supervisor or check. The new cancellation input signals only the existing supervisor, which cleans up its own group and descendants. The Linux PTY tests and real Herdr runs exercised the process and lock boundaries. The detached `nohup` tests protect both coordinator paths. I did not run a macOS PTY test or exercise a live coordinator publish. The existing macOS limits on parent death and detached descendants are documented.

## Final gate

Ran from `~/dev/utils/skills` in Herdr `t103z`; the checks ran in the build worktree. The terminal exited 0 and printed `check_gate sk-6r4.3: ok` then `gates fix/sk-6r4.3-cancel-gate: ok`. `~/dev/utils/skills/builds/sk-6r4.3/gates.json` records the passing commit above and exit 0 for every command, in order. The full plan includes the checks for the touched paths.

```sh
cd ~/dev/utils/skills
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.3 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

No implementation work remains. Coordinator owns publication and ticket close-out.
