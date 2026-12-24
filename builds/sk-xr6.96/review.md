# Review: sk-xr6.96

## Round 1 (at 6a101f8)
- Standards: a small helper in `loop_record.py` (`open_hold`, `hold_refusal`) and a guard at each script's entry, before any lock or effect. The tests follow the existing CLI fixtures.
- Spec: an open hold is the last `hold` with no later `recovery`. Stage moves don't close it, and legacy rows count. The refusal names the row and the recovery command, with `--resume-at` set to the held stage.
- **Important (Spec):** the guard refused `launch.py resume`. Resume logs its own recovery and is the documented way back after `hold-limit` (`models.md`), so that path would always be refused. Sent back.

## Round 2 (at b2867a2)
- The guard is on `round` and `closeout.py publish` only. A new test runs `hold-limit`, `reset-limit`, then `resume`: the session reopens, the recovery is logged, and the hold closes. `go-queue.md` says that restart and resume log their own recovery.

## Risk
- It refuses only when the stage log shows an open hold. On sk-cez that would have stopped the review → publish move that produced sk-x1e and sk-jbc.
- Retire, approved, regate and restart are unaffected.

Result: pass.
