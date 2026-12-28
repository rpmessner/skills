# Review: sk-6r4.3 at 29bb3cfc

## Standards
- No findings. Terminal loss goes into the existing cancellation path: `cancel(SIGHUP)` signals only the supervisor that `gate` started, which already owns process-group cleanup and Linux descendant reaping. Nothing kills by name. Only `gate` opens `/dev/tty`. A missing TTY (ENXIO, ENODEV, ENOTTY) means no watch, so `gate` run from a build's own shell without a TTY behaves as before.

## Spec
- Reproduced first, in Herdr. When `timeout` wraps `closeout.py gate` outside the foreground group, `hc kill` left the whole tree alive with the waiter lock (queued) or the lane lock (running) still held. The ps tables are in the report. After the fix, both trees were gone; the next waiter moved up and a new `flock` on the lane succeeded.
- `publish` and `regate` don't watch the TTY, and now keep an inherited `nohup` SIGHUP ignore (`honor_nohup`). The coordinator's detached runs keep surviving; closeout.md says how to launch them. SIGHUP was already a cancel signal (`GATE_CANCEL_SIGNALS`), so the only new behavior for them is respecting `nohup`.
- Tests cover a real PTY hangup in the queue and mid-run with a detached descendant, plus detached publish and regate under `nohup`. Each failed before the fix (or returned 129 without the nohup check) and passes now.

## Risk
- Linux only, as the report says. On macOS, cleanup still covers only the gate group, which closeout.md documents. The TTY is checked every 0.25 s while a gate waits or runs, which is cheap. The waiter file can stay until the next queue scan, but its lock is free, so the queue moves at once.

Verdict: pass.
