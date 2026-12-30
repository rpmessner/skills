# sk-l7t build report

Committed `c7c29f00` on `feat/sk-l7t-plain-factory`. The worktree is clean. Nothing was pushed.

- Replaced `factory/factory.yaml` in place with Open Factory Spec 0.2.0: `build` then `merge`. Build asks for pictures before implementation when a visible change has no approved picture or wording, and routes risky work to a reviewer. Merge requires docket's Approve answer for the exact verified PR head.
- Kept three workers: foreman, builder (adapted from `skills/dispatch/builder.md`) and reviewer. Removed the legacy coordinator, answerer, briefer, follow-up, presenter, recovery and writer definitions; the vendored schemas and their notice (Foreman ships its own schemas); and `test_builder_savings.py`, which asserted wording in the retired builder prompt. The dispatch guides are unchanged.
- Preserved `x-house.merge-types` byte-for-byte, including the two deleted-script entries in `protectedPaths`. Checked docket's reader and tests and ran `docket repo review-routing --json` against the new manifest committed to a scratch clone's cached `origin/HEAD`: production and personal still require review, prototyping does not. The scratch clone's working copy contained invalid YAML to prove docket was reading the commit.

**Try it:** From a current Foreman checkout with dependencies installed, run `mix foreman.check ~/dev/utils/skills-worktrees/sk-l7t-plain-factory/factory`. Ran this checker from an isolated copy of Foreman `76fda4d`: `Factory is valid.` The Foreman loader and stage-path probe also passed on the replacement and rejected the old route as expected. `scripts/check.py` reported zero errors; `docket check` reported valid with existing ticket warnings; `git diff --check` passed.

**Foreman handoff:** Foreman PR 47 removed `factory.pin` and the legacy generator, so there is no pin to update. Reviewed the staged diff against the ticket and checked both consumers. The current Foreman checker validates the folder and its path graph, not the natural-language conditions or live worker, gate and merge execution; those were not tested. No full suite run, per the brief.
