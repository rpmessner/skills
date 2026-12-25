# Report: sk-xr6.95 early regate

Branch `feat/sk-xr6.95-early-regate`, worktree `~/dev/utils/skills-worktrees/sk-xr6.95-early-regate`, base `4b67e32`.

## What changed

**Finding that set the scope.** The brief assumed a receipt for an older base is never accepted. It was accepted: `approved` never compared `gates.json`'s `base` with main, so a pass recorded before main moved could be approved and merged into the new main untested. The existing test `test_regate_preserves_approval` asserted that behaviour. The brief's own check ("if not, use tdd for the smallest closeout.py change") therefore applied, so `closeout.py` changed.

- `skills/dispatch/scripts/closeout.py`: `require_gates` takes an optional `base`. `require_approval` passes `a.target` (the main SHA fetched for this approval) for `approved` and `hand-over`. `queue` is unchanged: it re-tests its trial merges at the queue base. Receipts are not written differently; `gates.json` keeps its existing shape.
- `skills/dispatch/scripts/test_closeout.py`:
  - New `test_early_regate_is_reused_by_approval_until_main_moves_again`: regate with main unchanged, then `approved` passes with no gate run (the `gated` marker file is not recreated); a later move of main makes `approved` refuse with "gates ran against another base"; regate again, then `approved` passes.
  - Updated `test_regate_preserves_approval`, `test_approved_requires_current_gates` and `test_approved_accepts_only_the_recorded_document_paths` to the new rule (stale base refused; carried receipt names the current base).
  - Reordered `test_retire_does_not_notify_for_a_later_owner_verdict`. Its fixture merged main before the test's `approved` call, so the base-rule refusal fired. The test now approves before the simulated merge, which keeps its intent (a later owner verdict on the same head).
- `skills/dispatch/closeout.md`: new **Early regate** bullet under step 6, after **Solo builds**. It covers when to regate (next PR in line only, once per base, skip when `gates.json` already names the current main SHA and the head), that `approved` and `hand-over` refuse a receipt for an older base, and what to do on failure (`loop_record.py update --recovery`, report to Ryan, the failed regate removes the receipt).
- `.claude/skills/verify-merge-approval/` (required because `approved`/`require_gates` changed):
  - `world.py`: main's SHA is now a world state. A "main moves" change exists, and some starts have a receipt recorded against an older main. `approved` fetches main through a yield point, and the gate read snapshots the receipt's base.
  - `check.py`: `ExactGates` now requires `base` equal to main; `VerifiedPin` flags a printed pin whose gates ran against another base than the one fetched. Fixtures for base-less and older-base receipts are not exact.
  - `mutants.py`: the stale "no longer reads gates.json" mutant text moved to the new call; two mutants added for the new base comparison (VerifiedPin and ExactGates).
  - `SKILL.md`: `ExactGates` and `VerifiedPin` rows describe the base rule.

Not changed: `launch.py`, the dotfiles merge guard, docket, foreman, `go-queue.md`, the factory stage log, and `loop_record.py`.

## Evidence

- Red before the fix: `test_early_regate_is_reused...`, `test_regate_preserves_approval`, `test_approved_requires_current_gates` each failed with `approved` exiting 0 on a stale-base receipt (`0 != 2`).
- Green after: the four targeted tests passed. Full `test_closeout` before the retire-test reorder: 367 tests, 1 failure (the retire test above), now fixed and re-run green.
- `verify-merge-approval/check.py`: exit 0, "no rule breaks (up to 2 world changes per run)". Before the world change it exited 2 ("could not run"), which was the expected signal that the rule text had moved.
- `verify-merge-approval/mutants.py`: exit 0, 30 caught, no MISSED. Includes the two new base mutants.
- `scripts/check.py`: 0 errors.
- `verify-factory-stage-log/check.py`: no rule breaks.

## Review notes

Standards: the new comment is trimmed; no unrelated tidying; the test edits are minimal and explained inline.

Spec: each Done item is covered. The regate-before-Approve pass with no new gate run, and the later-main-move refusal, are both tested at the `closeout.py` CLI seam. `closeout.md` says when to regate, once per base, and what to do on failure.

Risk (approval path, fail-closed):
- A receipt without `base`, or with a `base` other than the current main, is now refused by `approved` and `hand-over`. Receipts written by `publish` and `regate` always carry `base`. Receipts from `closeout.py gate` carry the local tracking ref, so if the local ref trails origin the approval is refused until regate. This is the intended fail-closed behaviour, but expect more "gates ran against another base" refusals than before: any main move between publish and Approve now needs a regate first. That is the point of the early regate.
- No format, concurrency, or public API change. `gates.json` shape is unchanged.
- Known limit: the early regate is a coordinator procedure. Nothing triggers it automatically when main moves.
- Known limit: the verifier's base dimension is a model of the fetch and gate read, not of GitHub. It checks what `approved` prints at read time, as the skill's Scope section states.

Unverified: nothing from the brief's Done list was left unverified. The early-regate trigger (coordinator behaviour) is documented, not exercised by a test.

## Remaining work

None in scope. Sibling-ticket follow-up: `loop_record.py update --recovery` is the procedure's failure record; no code change was needed for it.

## Commits

- `7aaf0f7` feat(sk-xr6.95): refuse approval gates recorded against an older base
- `960f245` test(sk-xr6.95): model main moving under the gates.json receipt

## Final gate

`closeout.py gate sk-xr6.95` at HEAD `960f2456a33022d8a0fdaeb2f4cc00d0e009ff60`, `--gate-timeout 5400` (the first run at the default 1800 s timed out on `verify-merge-approval/check.py` under machine load; `builds/sk-xr6.95/gate-fail-1.log` is that run's local log, not committed). Result: `gates feat/sk-xr6.95-early-regate: ok`. All eight exit 0; receipt at `builds/sk-xr6.95/gates.json`, tip `960f2456…`, base_source `local_tracking_ref`.

Commands, in order:
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Terminals used: `t7rw` (first gate run, timed out; exited) and `t7s1` (passing run; exited). Both were labelled `ticket=sk-xr6.95 scratch=1`. No test sessions were started. Gate logs: `/tmp/claude-1000/s/697742458854/scratchpad/gate-sk-xr6.95-2.log`.
