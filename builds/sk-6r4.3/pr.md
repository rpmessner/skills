## Summary

Closing a build's check-run terminal now really cancels the run, whether it's waiting in the queue or running. Its queue place or lane is freed at once, instead of a dead run holding its place for half an hour (sk-6r4.3, seen with docket-8xg.1). The coordinator's detached publish and regate runs keep surviving.

```
closeout.py gate
+ open the controlling TTY (/dev/tty, even with stdio redirected); none → no watch
+ capture_gate(): every 0.25 s, if the TTY hung up → cancel(SIGHUP) → existing supervisor cleanup
  (process group, escalation, Linux descendant reaping), lock released
closeout.py publish / regate
+ gate_signals(honor_nohup=True): keep an inherited nohup SIGHUP ignore; SIGTERM/SIGINT still cancel
closeout.md  interrupted gates; how coordinators detach publish and regate
```

## Evidence

- **Reproduced in Herdr before the fix:** `timeout 180 closeout.py gate …` outside the foreground group. After `hc kill`, the whole tree survived, still holding the waiter lock (queued) or the lane lock (running). The ps tables are in `builds/sk-6r4.3/report.md`.
- **After the fix:** both trees were gone. The next waiter moved from position 2 to 1, and a fresh `flock` on the lane succeeded.
- **Tests:** a real-PTY hangup while queued and while running with a detached descendant, plus detached publish and regate under `nohup` with a real SIGHUP. Each failed before the fix (`gate tree survived`, or exit 129) and passes now.
- All eight repo gates pass (`builds/sk-6r4.3/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** every `closeout.py gate` started from a terminal, in every repo. Closing that terminal now ends the run, which was always the intent. `publish` and `regate` are unchanged, except that they now respect `nohup`. On macOS, only the gate's process group is cleaned up, as before. It edits `closeout.py`, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
