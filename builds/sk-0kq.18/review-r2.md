# Review: sk-0kq.18 round 2 at 691b4f68, plus coordinator merge 2cfefc82

## Round 2 (build)
- `prepare` resolves in this order:
  1. `--model`;
  2. `--complex`;
  3. a docket override;
  4. a confident Jev pick (>= 0.55), which `jev_model` maps to Luna, Sol or Astra;
  5. docket's resolved default (`docket_build_model`);
  6. the factory builder.

  A Jev pick goes through `available_model`, so limits still fall back. `loop.md` keeps `Model policy: jev` and `Model reason`, and unscored builds keep `Model policy: default`. On restart a `jev` build returns to docket's default, the restart baseline, unless it switched models. A red test (Jev Haiku over a docket Sol default launched Sol) passes now. 12 focused launch tests and 10 contract tests pass.
- No findings.

## Coordinator merge (main b2d82622, sk-0kq.14)
- After round 2, main gained sk-0kq.14, which conflicts in `models.md`. The merge keeps:
  - this branch's **Jev starts** paragraph;
  - main's rewritten **GPT tiers** paragraph, with Sol first and the shared Codex quota;
  - main's new **Top tier** paragraph.

  Main's Luna clause becomes "for mechanical chores (via Jev or `--model`)", as in this branch. A Jev Astra pick logs its reason as `Model reason`, which satisfies Top tier's logged-reason rule. No code conflicted. `test_launch -k jev -k model -k default`, `test_model_fallback` and `test_docket_contract` pass on the merged tree.

Verdict: pass.
