# Review: sk-xr6.101 at 82a1cfb (coordinator self build)

## Standards
- Smallest change: `regate` joins the existing `(gate, publish)` loop that adds `--gate-timeout` and `--admission-timeout`, and gets the same positive-seconds check. Its git-lock timeout is unchanged (that block is still for gate and publish only). One test, one doc clause.

## Spec
- `regate --gate-timeout 0.8` with a 30-second gate fails with "timed out after 0.8 seconds". It was red first: "unrecognized arguments: --gate-timeout 0.8".
- The existing regate tests still pass (approval kept, merge subject, legacy).
- `closeout.md` says to pass the publish's `--gate-timeout` to `regate` when the machine is busy.

## Risk
- An added optional flag; the default is unchanged. `verify-merge-approval` runs as a gate, since `closeout.py` changed.

Result: pass.
