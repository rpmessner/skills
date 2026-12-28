# sk-xr6.117 round 2 report

HEAD at gate pass: `5cc34e91bfcfb2ee6601596a0533c20f3ee638d2` (branch `feat/sk-xr6.117-check-start`).

## What changed

- `closeout.py` `gate_start`: the start row's evidence no longer holds a path. It was `gates started in <tree>`, which put a worktree or /var/tmp path in a committed stage log. It is now `gates started for <branch> by <terminal>`, or `gates started for trial merge by <terminal>` when there is no branch. The head is unchanged: it is the same head as the result row that follows.
- `loop_record.py` CLI `event` help now lists `check-start`.
- `closeout.md`: the sentence now reads "Before each gate receipt run, close-out writes a `check-start` event ...", which fixes the nit.
- Tests:
  - `test_gate_writes_the_start_before_the_run` asserts the evidence starts with `gates started for ` and contains no tree path.
  - `FactoryStageTest` checks every start row's evidence for `/` or `~` words.
  - The killed-pass test uses the new evidence shape.
- Commits, on top of round 1:
  - `224901d7` feat(sk-xr6.117): declare check-start stage-log event (round 1)
  - `d76b4e85` feat(sk-xr6.117): write check-start before each gate run (round 1)
  - `d25c386a` docs(sk-xr6.117): list check-start in the event CLI help
  - `5cc34e91` fix(sk-xr6.117): keep absolute paths out of check-start evidence

## Review findings

- Important (round 1, absolute path in evidence): fixed in `5cc34e91`. TDD red first: three tests failed on the tree path in evidence. Green after the fix.
- Nit (closeout.md wording): fixed in `5cc34e91`.
- Nit (CLI help lacks check-start): fixed in `d25c386a`.
- Risk (factory.yaml gains `check-start`): open, not a defect. Foreman's runner should accept the new event name. This is batched into foreman's runner update, as the review noted.

## Evidence

- Targeted tests (before the fix, 3 failures; after, OK). `test_loop_record` OK. `FactoryStageTest`, all 99 tests, OK.
- Gate run at `5cc34e91`, `closeout.py gate sk-xr6.117 --gate-timeout 5400`. All eight gates exit 0 in the receipt `builds/sk-xr6.117/gates.json` (tip `5cc34e91`). Gate commands, in order:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- Stage log, `builds/sk-xr6.117/loop.md`, the rows that matter for this pass:
  - `{"kind": "event", "event": "check-start", "stage": "correct", "foreman": "t8cw", "check": "gate", "head": "5cc34e91...", "evidence": "gates started for feat/sk-xr6.117-check-start by t8cw"}` at 23:28:39Z
  - `{"kind": "check", "check": "gate", "head": "5cc34e91...", "result": "pass", ...}` at 23:54:49Z
  - Start and result heads match.

## Process notes (disclosed)

- My first gate run (terminal `t8cf`) invoked the main checkout's `closeout.py`. That copy is on `main` and has none of these changes, so it wrote a pass receipt and result row (23:28:19Z) but no start row. The test gates still ran in the worktree tree and passed. I deleted that receipt, then reran through the worktree's `closeout.py`. The rerun (terminal `t8cw`) is the pass reported above. The first pass's result row remains in `loop.md` at line 35, before the start row, and has no paired start.
- The brief's command form named the main checkout's `closeout.py`. I took the worktree's copy because it is the code under test. Flagging in case the coordinator wants the main path.

## Not run / remaining

- Installed docket: `docket check` in the main checkout exits 0, `valid: true`, no errors. The warnings are pre-existing (uncommitted tickets, claimed-but-idle builds). This did not check `check-start` rows.
- docket's `loop_record.rs` reader: checked by reading source only. `StageEntry` keeps unknown keys in `raw`, so a `check-start` row parses. I did not run it against a scratch `loop.md`.
- Foreman stage-log reader: no runnable verb found (`foreman help` prints only a usage warning). Not run.
- Scratch `loop.md` check with the line: not run against docket or foreman for the reasons above. The Python readers are covered by `test_loop_record` and the `CheckStartTest` class.
- No push, PR, merge, ticket status change, docket question/hold/release/go, or sibling work.

## Terminals

- `t8cf` (first gate run, exit 0, invalid driver): exited.
- `t8cw` (rerun, exit 0): exited.
- Both were started with `--label ticket=sk-xr6.117 --label scratch=1`. Both exited on their own, so no `hc kill` was needed.
