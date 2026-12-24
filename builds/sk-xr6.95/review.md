# Review: sk-xr6.95

## Standards
- Small change to `require_gates`/`require_approval` (an optional `base`). Tests follow the existing CLI fixtures.
- `verify-merge-approval` world, check and mutants are updated with the rule. `check.py` exits 0, and `mutants.py` catches all 30 mutants, including two new base mutants.

## Spec
- The early regate is reused: with main unchanged, `approved` passes after a regate without another gate run. A later move of main makes it refuse ("gates ran against another base"), and another regate then lets it pass.
- `closeout.md` → step 6 → **Early regate**: next in line only, once per base, and what to do on failure.
- **Finding beyond the brief, accepted:** the brief assumed `approved` refused a receipt for an older base. It didn't. On 2026-12-23 it printed PR 350's pinned merge on a base two merges old, and only the coordinator's manual check caught it. Making `approved` and `hand-over` compare the receipt's base with the fetched main closes that gap. It is the check the ticket's "Leaves alone" assumed existed.
- The retire test was reordered so it approves before its simulated merge, which keeps its intent.

## Risk
- `approved` now refuses more often: every merge needs a gate record at the current main. That's the intended safety rule. With the early regate, the next PR in line usually already has one. `queue` is unchanged.
- The dotfiles merge guard is unchanged. It still checks the pinned head.

Result: pass.

## Coordinator fixture fix (at the merge of 789bf7e)
- After merging main, `verify-merge-approval/check.py` could not run: sk-xr6.84 had added a passing gates.json fixture with `timing` lines but no `base`, which this branch's rule never accepts. `6f0b4d8` gives that fixture the same base (`'f' * 40`) as the other exact fixtures. Nothing else changes.
- Evidence: `verify-merge-approval/check.py` finds no rule breaks.

Result: pass.

## Round 2: merge of main d4bdb0a (at 19e68bb)
- The only conflict was `test_closeout.py`: both sides added tests at the same spot. Both were kept: this branch's early-regate test and main's tip-merge republish tests. No code path changed. All eight gates pass.

Result: pass.
