# sk-gmv.2: dispatch scripts audit

Research only. Nothing was deleted or changed. Audited `origin/main` at `576e0235`. The owner decides before anything is removed.

Tables with a verdict for every file and every function group: [`evidence/scripts.md`](evidence/scripts.md), [`evidence/functions.md`](evidence/functions.md).

## Answer in short

- Non-test code in `skills/dispatch/scripts/`: **13,798 lines** (13,169 in `.py` plus the 629-line `coordinator-start`). Tests: 21,080 lines.
- **Deleting is a small win.** Everything I can show nobody needs is about 480 lines now and 375 more later (`recheck.py`). That takes the folder to **13,317**, then **about 12,940**.
- **Moving is the big win.** About 6,180 lines are code that is right to keep but lives in the wrong place: docket, foreman, a harness package or `devserve` already own the thing it works on. If every move lands, **about 6,760 lines remain in dispatch**. Total code does not shrink; ownership gets clearer, and the fix churn moves to the tool that owns it.
- **Prose is a second wave.** The only prose candidate I can size is brief rendering (197 lines in `launch.py`). It depends on sk-gmv.1's rule and on what the runner needs. Not counted above.
- The 136 fix commits (the ticket says 119; I counted subjects containing `fix`) cluster in `closeout.py` (51), `launch.py` (44), `go-state.py` (11), `model_fallback.py` (7), `sync-main.py` (6). Most of those code paths guard something real. The pattern is that several fixes repair the checkers themselves (sk-xr6.81, sk-xr6.69 in capture checks; sk-xr6.10, .19, .4 in stage-log retries; sk-xr6.82 in the gate supervisor).

## How I judged

The rule is sk-gmv.1's draft: keep code only for an irreversible action, state shared between agents, strict validation or heavy parsing. "Has it happened" means a ticket id in a fix commit subject. I read the docstring, function list and callers of every file, and the git subjects of fixes; I did not read every function body. Group verdicts in `functions.md` are recommendations to confirm in the ticket that does the work. Callers come from `rg` across this repo, docket, foreman and dotfiles (read-only).

## Always keep (the epic leaves these alone)

| What | Where | Why | Evidence |
|---|---|---|---|
| Approval pinned to the approved head, merge command printing | `closeout.py` `approved`, `require_approval`, `build_pull`, `merge*` (328 lines); `merge_queue.py` (33) | Irreversible merge | sk-l3n, sk-vyt, sk-4wr.10, sk-3bm, sk-xr6.42 |
| Gate running and gate records | `closeout.py` gate runner (400) | Gates are the proof the merge is safe | sk-4j8, sk-xr6.72, .82, .84, sk-xr6.22 |
| Tip merge and regate | `closeout.py` (163) | Approved head going stale | sk-4wr.7, sk-ujc, sk-mar |
| Review evidence check | `closeout.py` (87) | Publishing with no review | sk-zss.6 |
| Guards on the agents | `launch.py` agy and codex installs (127) | Build writing docket records | sk-mav |
| Merge-approval hook | `~/dev/dotfiles` `merge-approval.py` (outside this repo) | Enforces the above | `verify-merge-approval` models it |

## Verdicts by file (summary; full table in `evidence/scripts.md`)

| Verdict | Files |
|---|---|
| Delete | `scores.py` (98) with `loop_record` scores (60); `worktree_sweep.py` `--move` migration (about 130); `closeout.py` capture validation (about 190, owner's call); `recheck.py` (375, after the runner wakes coordinators) |
| Keep, stay in dispatch | `launch.py` prepare and round checks, guard installs, `closeout.py` publish core and retire, `loop_record.py` stage log, `handoff_model.py`, `docket_query.py`, `docket_contract.py`, `merge_queue.py`, `worktree_sweep.py` sweep |
| Move | see "Where code should live" |
| Prose | `launch.py` brief render and fill (197), second wave |

## Counts

| Step | Non-test lines | Change |
|---|---:|---:|
| Today | 13,798 | |
| After the first three deletions | 13,317 | -481 |
| After `recheck.py` goes | 12,942 | -375 |
| After every move lands (def sizes of moved groups, about) | 6,760 | about -6,180 |

The first two rows are measured with `wc -l` and `ast`. The last row sums function sizes of the moved groups, so it leaves out each file's imports and argparse setup; treat it as within about 5%. Tests move or go with their code (21,080 lines today).

## First three deletions, each one PR

1. **Scores** (about 160 lines plus `test_scores.py`, 69). Delete `scores.py`, `measure_scores`, `append_scores`, `build_stages`, `score_config`, `_publish_minutes`, the `append_scores` call in `closeout.py` retire (line 2591) and the one sentence in `closeout.md:83`. Evidence: one commit (sk-rjs), no fixes, only caller is a report nobody's procedure runs. Check before deleting: nothing reads `- Scores:` lines in old `loop.md` files (foreman `tally.ex` is the one place to grep).
2. **One-time worktree move** (about 130 lines plus tests). In `worktree_sweep.py` remove the `--move` path: `move_tree`, `pi_rewrites`, `brief_rewrite`, `dependent_rewrites`, `FileRewrite`, `has_agy_conversation`, `MigrationRefused`, `write_file`. Evidence: added 2026-12-20 by sk-6us; `recovery.md:48` calls it "the one-time move". Condition: every tracked repo has been swept with `--move` or the owner says it is no longer needed. Keep the sweep that deletes merged worktrees.
3. **Capture validation** (about 190 lines plus tests). In `closeout.py`: `check_captures`, `capture_sections`, `capture_file_lines`, `check_owner_names`, `added_capture_lines`, `capture_source_lines`, `recapture_message`, `require_capture_ancestor`, `capture_neutral`, `check_capture_head`, `publication_design`, `template_lines`. Evidence: it has needed fixes itself (sk-xr6.69, sk-xr6.81 twice over, sk-pif). Cost: a stale picture could reach a PR; the reviewer and the owner see it. This one is the owner's call. If the owner declines, there is no third deletion that is both safe now and in this size range; `recheck.py` waits on the runner.

## Effect on the foreman runner

- **Deleting scores, the sweep move and capture checks changes no runner interface.** Foreman's lib never calls `scores.py` or `worktree_sweep.py`. `closeout.py publish` is what runs the capture checks; the runner keeps calling publish and just gets fewer refusals.
- **Moves change paths.** The runner calls `launch.py`, `closeout.py`, `loop_record.py`, `instruct.py`, `go-state.py`, `validate_result.py` and `file-design-question.py` by path from the skills main checkout (`factory-runner.md:137`; foreman `hold.ex`, `drive.ex`, `question.ex`, `packet.ex`, `records.ex`, `replay.ex`, `repo_facts.ex`, `commands.ex`, `tally.ex`). Each move needs the foreman call sites changed in the same step, or a one-line forwarding shim left behind for one release. Foreman also holds copies in `test/fixtures/runner/dispatch.py` and `tally/loop_record.py` that would go stale.
- **`recheck.py`** is not called by the runner. It is a systemd and launchd service in dotfiles (`services/dispatch-recheck/`) that wakes coordinators. It can go when the runner owns waking; until then it stays.
- **The spec has to change first.** `factory-runner.md:72` says "Porting the dispatch scripts to Elixir. The scripts stay the one implementation of each step (Q4)." Moving `tally` and `validate_result` into foreman is not a port to Elixir, but it breaks "one implementation in the skills repo". The owner should confirm Q4 still stands before any move into foreman.
- **Other callers outside this repo:** docket calls `coordinator-start` (`paired.py:25`, `coordinators.rs:117`) and `closeout.py` (`gate_locks.rs:939`); dotfiles hooks name `closeout.py`, `instruct.py`, `go-state.py`, `loop_record.py` (`stalled-go.py:62`, `role_commands.py`) and `hc-contract.py` (`herdr-contract.sh`). Every move touches these.

## Where code should live

| Code | Lines | Home | Why |
|---|---:|---|---|
| Slots and capacity grants (`launch.py`) | 397 | docket | docket has `slots.rs`, `capacity.rs`, `build-slots.md`; dispatch re-checks its grants |
| Gate runner (`closeout.py`) | 400 | docket | docket owns gate locks and `docket pull`; gates are the record of a pull |
| Record and document publishing (`closeout.py`) | 336 | docket | "docket records" per the root AGENTS.md |
| `go-state.py` | 715 | docket | post-processes `docket ready --go` and `docket coordinator` JSON |
| `ask.py`, `instruct.py`, `file-design-question.py` | 878 | docket | asks and instructions are docket records |
| `ready-repos.py` | 64 | docket | docket's registry lists the repos; check first that `docket ready` does not already cover it |
| `coordinator-start` | 629 | docket | docket already hard-codes its path in three places |
| `tally`, `validate_result.py`, `repo_factory.py` | 487 | foreman | read-only consumers of runner data and the factory file |
| Harness glue and `model_fallback.py` | 1,317 | one harness package (own folder, own tests) | Pi, agy, Claude and Codex specifics; the 7 fixes in `model_fallback.py` all track harness UI changes |
| `hc-contract.py`, `hc_version.py` | 335 | dotfiles (`scripts/herdr-contract.sh` is already there) | Herdr's CLI contract |
| `preview-cleanup.py` | 115 | `devserve` skill | it removes devserve previews |
| `house_toml.py`, `run_tests.py`, `docket_contract.py` | 361 | `scripts/` of this repo | used outside dispatch (check.py, sync.py, devserve, link.py) |
| `sync-main.py` | 415 | with the records move | same checkout-lock and records logic |
| Stage-log writer (`launch.py`) | 194 | `loop_record.py` | same log, two writers today |

I do not recommend one big move. Docket first (slots, gates, records): it has the most churn and the Rust types already exist. Foreman second. The harness package last, since it is the least entangled.

## Verify skills

| Skill | Lines | What it models | Verdict |
|---|---:|---|---|
| `verify-factory-stage-log` | 1,191 (TLA+ model, mutants, replay, `check.py`) | The stage log dispatch writes against `factory.yaml` | **Keep.** Its trigger paths name `launch.py` `factory_step` and `loop_record.py`; moving the stage-log writer into `loop_record.py` makes the skill narrower. In flight: sk-xr6.99 (the check leaves `FactoryTables.tla` dirty on some runs) shows the upkeep cost: a generated file committed and rewritten by the check. Settle that in sk-xr6.99 before anything else |
| `verify-merge-approval` | 894 (`world.py`, `check.py`, mutants) | `closeout.py approved`, the merge guard and docket's pull JSON | **Keep**, always-keep. Its description names `closeout.py` functions and the dotfiles hook; **every closeout move must update the paths in its description and `check.py`** |

Upkeep rule to adopt: a move or delete PR that touches a path named in either skill's trigger list runs that skill's `check.py` and updates the trigger list in the same PR. Together they are 2,085 lines, 15% of the dispatch non-test size, and both cover code the owner has said to keep.

## In-flight changes that matter (all on `origin/main`'s future)

- **sk-xr6.95** adds regate-before-approval in `closeout.md` and `closeout.py`'s tip-merge area. It lands in code marked keep; do the gate-runner move after it merges.
- **sk-xr6.98** changes slot redemption for `resume` grants in `launch.py`. It lands in the slots group marked move to docket; do that move after it merges, or the fix will be redone in Rust.
- **sk-xr6.99** fixes `verify-factory-stage-log`.
- **sk-nrc** (retire removes compile caches) touches `closeout.py` retire; keep.
- **sk-78y** brings fork changes into skills; the ticket mentions autocompact flags for Claude builds, which land in `launch.py` harness glue (move group).

None of the three first deletions conflicts with these.

## Proposed tickets (not filed)

1. Delete scores (first deletion).
2. Delete the worktree-sweep `--move` migration (after the owner confirms it ran).
3. Delete capture validation in closeout (owner's call).
4. Decide runner Q4 ("scripts stay in skills") before any move into foreman.
5. Move slots and capacity grants to docket (after sk-xr6.98).
6. Move the gate runner and record publishing to docket (after sk-xr6.95).
7. Move `go-state.py`, `ask.py`, `instruct.py` to docket.
8. Harness package: Pi, agy, Claude and Codex glue with `model_fallback.py`.
9. Move `tally`, `validate_result.py`, `repo_factory.py` to foreman.
10. Delete `recheck.py` when the runner owns waking.
11. Split `launch.py start` (360 lines) and `closeout.py main` / `execute` (191).
12. Verify-skill upkeep rule in the PR checklist.

## Review notes

- **Standards:** report only; no code touched, no tickets filed, other repos read-only.
- **Spec:** every non-test file has a verdict with evidence. Line count, three deletions, runner effect, destination and verify skills are all stated.
- **Unverified:** I did not read every function body. Group sizes and verdicts for `closeout.py`, `launch.py` and `loop_record.py` rest on names, docstrings, subcommands and fix subjects. "Nobody reads Scores" and "the migration has run" need a check in their tickets. "Fix" counts are subject matches. `ready-repos.py` and `coordinator-start` destinations need a look at what docket already offers. The "about 6,760" figure excludes module overhead. No tests, gates beyond `check.py`, or browsers were run.

## Gates

No files in the worktree changed (HEAD 576e0235). Command: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-gmv.2 --gate 'python3 scripts/check.py')`. Result: `check_gate sk-gmv.2: ok`, exit 0, terminal t7z7 (exited; no kill needed).
