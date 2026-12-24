# Review: sk-xr6.97 at 281b9c9

## Standards
- Small changes in `launch.py`: a `--model` option on `round` that shares restart's spec check (`MODEL_SPEC_ERROR`), an `inherited_step_up` helper, and one branch in the grant choice. The tests follow the existing round fixtures.

## Spec
- `round --model` wins over stuck-review and step-up. A live build on the same harness switches in place; a build whose terminal is gone, or a harness change, starts a new session in the same worktree and space. A limited explicit model is refused before anything is written. Selection without `--model` is unchanged; it is still gated on `model is None`.
- A `step_up` grant is redeemed only for a `fix_round` that does not step up, and a line is printed. Other job pairs still refuse (`test_round_cannot_use_another_jo…`).
- The ys4 refusal (`slot granted to step_up, not fix_round`) reproduced red, then passed.

## Risk
- It changes only `round` and grant redemption. A `step_up` grant used by a plain fix round is the same one slot. Docket is unchanged.

Result: pass.
