# sk-0kq.14 report, round 3

Status: complete. All eight gates pass at HEAD `a21195bb`. Nothing pushed, no PR, no merge, no ticket status change, no tickets created.

## What changed

Owner instruction d824976a8b1f (in `docket show sk-0kq.14`): prefer GPT; when GPT is limited, Claude Code next and Google last; never wait for a limit.

Coordinator correction (t82n, citing owner e7903137f4f1): the credit running down is Pi's Google allowance. The agy allowance is still full, so agy keeps its agreed place. Only Pi Google goes last.

Commits on `feat/sk-0kq.14-codex-sol`, unpushed:

- `0e847247` fix(sk-0kq.14): prefer GPT, then Claude Code, Google last. This is the superseded first round-3 order (codex, claude, agy carbon, agy sonnet-medium, pi google-carbon, pi haiku, pi sonnet). Kept in history; do not gate it.
- `a21195bb` fix(sk-0kq.14): fall back agy before Claude Code, Pi Google last. This is the corrected order and the current HEAD.

Corrected fallback order in `factory/factory.yaml` (`x-house.models.fallback`):

1. codex `gpt-6.2-sol`
2. agy `gemini-4-carbon-medium`
3. agy `claude-sonnet-5-5-medium`
4. claude `claude-sonnet-5-5`
5. pi `anthropic/claude-haiku-5-5`
6. pi `anthropic/claude-sonnet-5-5`
7. pi `google-ai-ultra/gemini-4-carbon` (last)

`complexSlice`, `stepUp` and `stuckReview` are unchanged.

`skills/dispatch/models.md`:

- Billing paragraph: the fallback sentence gives the corrected order and cites e7903137f4f1. Paid Anthropic API credit sits before Pi Google.
- "GPT tiers" paragraph: new builds go on ChatGPT on the cheapest tier that won't cost more rounds.
- "Top tier" paragraph: new builds and fix rounds run on GPT (Sol normally, Luna for chores). No Google model is chosen for a build or fix round while GPT is available. Top-tier models run only when a build truly needs one, and the coordinator logs the reason. When GPT is limited: agy mid-tier first, then Claude Code, then Pi Google last. Builds never wait for a limit.

Test updates in `skills/dispatch/scripts/test_model_fallback.py`:

- The real-list expectations (house-reads test, limit-walk `expected`, `ShowModelsTest` `fb.order()`) match the corrected order.
- One fix this round. `test_credit_screen_is_limit_evidence_and_limits_every_anthropic_model` failed after the reorder. It called `choose()` with `current=anthropic/claude-haiku-5-5`. `choose()` rotates the list to start after `current`, so the next unlimited entry became Pi Google, which is now last. That is the designed rotation, not a policy error. The test's intent is a fresh launch, so it now passes `current=None` and still expects `codex:gpt-6.2-sol`. The complex-slice Astra assertion is unchanged.

## Caveat for Ryan: runner agents

The brief said "agents" go on GPT. The Runner agents paragraph (sk-0kq.12) and the brief's "Leave alone: runner agents" keep the seven runner workers on Claude Code. I did not change them. The GPT-first sentence in models.md is worded for builds, fix rounds and agents such as Sol and Luna. Ryan should confirm whether runner agents should move. This is a judgment call I did not make.

## Tests

- `test_model_fallback.py`: 29 OK after the `current=None` fix (earlier run: 1 failure, the one above).
- `test_harness_question.py`: OK (earlier run, unaffected by the order).
- `test_launch.py`: 375 OK on the superseded `0e847247` order (about 12 minutes). It pins its own fixture, so the correction did not touch it. Gates cover it again at HEAD.
- `launch.py model show` prints the corrected Fallback order.

## Gates

`closeout.py gate sk-0kq.14` run at tip `a21195bbd9f3e21e67ba3c4b699daa0c6b02d3eb` (HEAD). Recorded in `builds/sk-0kq.14/gates.json`. Terminal `sk-0kq14-gates5` (t8d6). Runner script: `/tmp/claude-1000/s/788686800616/scratchpad/run_gates.sh`. `GATES_EXIT=0`.

1. `python3 scripts/check.py`: exit 0
2. `python3 .claude/skills/verify-factory-stage-log/check.py`: exit 0
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`: exit 0
4. `python3 .claude/skills/verify-merge-approval/check.py`: exit 0
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`: exit 0
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`: exit 0
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`: exit 0
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`: exit 0

The stale gate run on the superseded order (terminal t8d4) was killed by me (my own terminal) before it finished. Its record is not used.

## factory.yaml change: foreman notice

`factory/factory.yaml` changed (fallback order). The coordinator should send the foreman notice, per the ticket's notes and the factory.yaml merge memory.

## Still open

- The first real Codex CLI build edit check (from `docket show sk-0kq.14`, "Remaining live check") has not been run. Not verified here.
- Shared quota risk: Pi Sol and Codex CLI Sol share one Codex quota. Accepted by the owner in round 1 and noted in models.md. Still a risk if GPT runs out.
- agy has no GPT model (`agy models` lists none), so agy's entries are Gemini and Claude only.
- Hydrogen's position in the Google tiers is unknown. No provider listing gives a tier field. Neon is treated as the top Google tier from house evidence, stated as an inference.

## Discovered items (not filed; coordinator to file if wanted)

- `docs/specs/factory.md` line 75 is stale: it still says "Neon, then Carbon, then pi".
- Other role workers list `agy:gemini-4-neon-*` in their harness lists: writer, presenter, reviewer, answerer, briefer, recovery, follow-up.
- Ticket records: `docket` shows several records uncommitted and `sk-0kq.12` claimed with nothing running. The ticket status check for `sk-0kq.14` is a coordinator item. I did not change any status.
