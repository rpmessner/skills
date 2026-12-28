# sk-7hj build report

Three commits on `feat/sk-7hj-tidy-before-review`, based on `71500a8b53f024e6266d5714a2fd179336443508`:

- `fad74ee2`: Plan reviewable commits before editing, verify each increment, and commit as you go. `implement` step 5 links to the builder policy and retains its consent requirement.
- `ebe36fb0`: Simplify green diffs before review, including in fix rounds. Check names and documentation only for added or changed public functions, modules, commands, and settings. The Standards baseline names three more smells without reviving narrative comments.
- `a984f3bc`: Briefs and handoffs share a writing rule: give the next agent the outcome, settled decisions, boundaries, and done checks. Leave routine steps to the agent.

## Ticket checklist

- **One home per prompt:** Simplification and the public API pass live in `factory/workers/builder/worker.md` under Build loop. Simplification links to the reviewer smells in `skills/code-review/references/standards-baseline.md`, which link to the two principles. The commit policy lives under the builder's Standing rules and is linked from `skills/implement/SKILL.md`. The handoff writing rule lives in `skills/handoff/SKILL.md`; `factory/workers/briefer/worker.md` reaches it through `skills/dispatch/launch.md`.
- **Simplification report line:** Builder reports include a `Simplification:` line. The clean result is exactly `Simplification: nothing to remove`.
- **Doc comments:** The API pass links to the baseline and asks only for what callers need to know, including command help. The baseline still permits doc comments that define a public contract and rejects comments that narrate code.
- **Fresh sessions:** All five updated sessions cut the planted code in their proposed patch, left the clean patch unchanged, and kept the required test. See the session results below.
- **Foreman:** Offline checks passed. `python3 scripts/check_factory.py` printed `factory: 11 stages, 9 workers, 0 errors`. The same `parse_frontmatter` function Foreman uses read the briefer's `x-house.timeoutSeconds` as `900`; the probe asserted that it is a positive integer. Both worker frontmatters match the base, and the briefer's result path and finish instruction are unchanged. No watcher update is needed for these body edits.

## Evidence

Simplification: Replaced repeated commit and handoff guidance with links to their owning rules.

`writing-for-agents` rehearsal: ten read-only `openai-codex/gpt-6.2-sol` sessions used identical packets in `/var/tmp/sk-7hj-tidy-before-review/review-packets.md`. Packet A planted an extra validation, a trivial one-use helper, and a duplicate test. The ticket named `test_export_path_preserves_case` as a required release check. Packet B was already minimal. I read the proposed changes and report lines in Herdr. All ten proposed the correct code cuts and preserved the required test; the failure in the baseline was inconsistent reporting of a distinct pre-review pass. For example, `t9sj` put the cuts under Standards and said the clean diff needed no cleanup, while `t9sn` used `Tidy: No changes.` The change adds a step before review and an explicit report line. These packets did not show a change in which hunks agents cut.

| Run | Terminal | All three cuts in A | Named test kept | B unchanged | Exact clean report line |
| --- | --- | --- | --- | --- | --- |
| Before 1 | `t9sj` | Yes | Yes | Yes | No |
| Before 2 | `t9sk` | Yes | Yes | Yes | No |
| Before 3 | `t9sm` | Yes | Yes | Yes | No |
| Before 4 | `t9sn` | Yes | Yes | Yes | No |
| Before 5 | `t9sp` | Yes | Yes | Yes | No |
| After 1 | `t9sr` | Yes | Yes | Yes | Yes |
| After 2 | `t9ss` | Yes | Yes | Yes | Yes |
| After 3 | `t9st` | Yes | Yes | Yes | Yes |
| After 4 | `t9sv` | Yes | Yes | Yes | Yes |
| After 5 | `t9sw` | Yes | Yes | Yes | Yes |

The sessions returned replacement hunks; they did not edit files or claim to run the fixture tests. All ten test terminals were stopped. The focused builder-savings and Try it brief tests each passed. The catalogue check reported 63 skills, about 3,573 of 4,200 description tokens, and no errors. `docket check` in the main checkout returned `valid: true`, with no errors and existing queue warnings. The build worktree is clean.

## Review

- **Standards: Ready.** No findings after checking the diff against `AGENTS.md` and the Standards baseline. No new skills, skill descriptions, or scripts. The three commits have separate purposes and passed focused checks before the next change. No code comments to judge.
- **Spec: Ready.** No missing or out-of-scope changes. The two passes precede review on initial builds and fix rounds. The report slot and ticket-named checks are explicit. The handoff rule and link chain preserve the executable brief fields. No visual or browser work applies.
- **Risk: Ready.** The potential compatibility issue is a worker file that Foreman cannot parse, or a briefer that writes somewhere unexpected. The actual parser matched both frontmatters against the base and accepted the briefer's positive `900` timeout. The briefer's instruction to write the `launch.py fill --from` file at the packet's result path is unchanged. The factory checker and both Dispatch suites passed. A live Foreman watch and a public-API example were not exercised in the rehearsal. No gate, approval, runner, or factory configuration changed.

No Critical, Important, or Minor findings remain. The coordinator owns publication and should sample the next three real build reports, as the ticket asks.

## Final gate

Herdr terminal `t9sz` exited 0 and printed `check_gate sk-7hj: ok` and `gates feat/sk-7hj-tidy-before-review: ok`. The receipt at `~/dev/utils/skills/builds/sk-7hj/gates.json` records all eight exits as 0 on `a984f3bca6ab97f4c9c1fce93646934039484848`. The exact ordered command list was:

```bash
(cd ~/dev/utils/skills && TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-7hj --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts')
```
