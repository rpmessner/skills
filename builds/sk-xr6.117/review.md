# Review: sk-xr6.117 at d76b4e85 (base a30f996b)

## Spec
- The start row is written with the same `commit` the result row uses, on gate, publish and regate, and tests prove it. That's docket's condition. Docket's coordinator accepted the shape (docket-boo.11), so docket's reader takes it. Queue probes write no start, which is fine: they're not receipt runs.
- Accepted: a logged run with no `HC_TERMINAL_ID` now refuses before the gates instead of after them, saving a wasted 30-minute run.

## Standards
- **Important:** `evidence=f'gates started in {tree}'` puts an absolute path in tracked `loop.md`: the worktree under the home folder, or a throwaway `/var/tmp/tmpXXXX` trial directory. Records are written with `~`, and the commit guard rejects local paths in a diff, so a records PR carrying these rows can be refused. The trial path also means nothing later. Use stable, path-free evidence, for example `f'gates started for {branch} by {HC_TERMINAL_ID or "unknown"}'`, and add a test that the row holds no absolute path.
- Nit: closeout.md says "Before each gate run". Make it "before each gate receipt run" (queue probes write none).
- Nit: add `check-start` to the `event` CLI help in loop_record.py.

## Risk
- `factory.yaml` `x-house.stageEvents` gains `check-start`. It's batched into foreman's single runner update after the sk-04s work.

Verdict: send back for the Important finding.
