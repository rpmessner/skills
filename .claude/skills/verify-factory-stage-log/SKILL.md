---
name: verify-factory-stage-log
description: Model-check that the stage log dispatch writes follows factory/factory.yaml for every order of procedures. Use before committing a change to factory/factory.yaml stages or edges, FACTORY_STEPS or factory_step in launch.py, the stage log in loop_record.py, or any factory_step call in launch.py or closeout.py.
---

# Verify the factory stage log

A TLA+ model of one ticket's builds moving through the dispatch procedures, checked with TLC for every order of those procedures. Run everything from the repo root. `V` below is `.claude/skills/verify-factory-stage-log`.

## The two rules

1. **On graph.** Every stage change a dispatch procedure logs is a step `factory/factory.yaml` allows. Harm when it breaks: the build is counted off-graph in `loop_record.py tally`, and phase 1 of the factory (docs/specs/factory.md, decision 6) cannot finish.
2. **Tracked.** When a procedure finishes, the last logged stage is the stage that procedure put the build in. Harm when it breaks: docket shows the wrong stage for the build, the log leaves out real steps, and the tally counts the build as clean.

Rule 1 is the invariant `OnGraph`. Rule 2 is one invariant per place a build can be:

| Invariant | The build is | The log must say |
|---|---|---|
| `StartTracked` | prepared / in or after a design round / building | `prepare` / `design` / `build` |
| `FixRoundTracked` | in a fix round on review findings | `correct` |
| `PublishTracked` | past publish's gates, pull request not posted | `publish` |
| `AwaitingTracked` | waiting for Approve | `merge-approval` |
| `ApprovedTracked` | Approve verified by `closeout.py approved <ticket>` | `integrate` |
| `MergedTracked` | merge verified by `closeout.py retire` | `close-out` |
| `EndTracked` | retired | `end` |

## Does your change touch it

Yes if it changes any row here. The first two rows are generated from the code on every run, so you never edit them in the model.

| Model (`V/FactoryStageLog.tla`) | Code |
|---|---|
| `Edges`, `Wildcard` (generated) | `factory/factory.yaml` stages, `to:` edges, `x-house.abandon`, read by `loop_record.stage_graph` |
| `StepRows` (generated) | `FACTORY_STEPS` in `skills/dispatch/scripts/launch.py` |
| `Steps`, `Log` | `factory_step`, `_log_failed` in `launch.py` |
| `From`, `Allowed` | `record_stage` (its `make`), `classify` in `skills/dispatch/scripts/loop_record.py` |
| `Prepare`, `SelfStart` | `launch.py` `main` (`prepare`/`go` branch), `prepare`, `check_retired` |
| `Launch`, `Restart` | `launch.py` `start` (its `factory_step` call), `LIFECYCLE` |
| `Round` | `launch.py` `main` (`round` branch), `prepared`, `prepare_round` |
| `PublishGates` | `gates`, `read_build` in `skills/dispatch/scripts/closeout.py` |
| `PublishPost` | `closeout.py` `push`, `post_pull_request` |
| `Approved` | `closeout.py` `approved`, `require_approval` |
| `RetireTicket` | `closeout.py` `check_retire`, `ticket` |
| `RetireBranch`, `RetireUnchanged`, `RetireDesign` | `closeout.py` `remove_branch`, `check_retire` |
| `RunPrintedCommand` | `_log_failed`; `skills/dispatch/SKILL.md` → Factory ("run the command it prints") |

A new `factory_step` call site, or a new condition on an existing one, is a change to the hand-written rows even when no table changed.

**Sync commit:** `b583e3134e80bdfcbf82d5ea70629fb37c7e1bf1`. The model was last confirmed to describe the code at this commit. To see what moved since:

```sh
git log --oneline b583e3134e80bdfcbf82d5ea70629fb37c7e1bf1..HEAD -- factory/factory.yaml skills/dispatch/scripts/launch.py skills/dispatch/scripts/loop_record.py skills/dispatch/scripts/closeout.py skills/dispatch/SKILL.md
```

If that lists commits you did not check with this skill, the pass below may describe old code: ask the user to run `/maintain-formal-verification-skill`.

## Run

```sh
python3 .claude/skills/verify-factory-stage-log/check.py
```

About 2 seconds. It rewrites `V/FactoryTables.tla` from the code, runs TLC 1.7.4 on `NoFaults.cfg` (every stage-log write succeeds) and `OneFault.cfg` (one write fails, and the coordinator runs the printed command), and prints one line per state that breaks a rule. The first run installs TLC and Java through `mise` and needs the network; otherwise set `TLA2TOOLS` and `JAVA`.

- `KNOWN`: listed in `V/known-findings.txt`; these are the findings below, already reported.
- `NEW`: your change, or drift, broke a rule somewhere it held before.
- `GONE`: a known finding no longer occurs.
- Exit 0 only when no rule breaks at all. `check: only the known findings` with exit 1 is the baseline today.
- `TLC did not finish` is an error in the model or toolchain, never a finding.

## Read a NEW line

1. Get the path. Check `V/FactoryStageLog.tla` with the `/statechart` skill, once with config `V/NoFaults.cfg` and once with `V/OneFault.cfg`, giving it `V/view.ts` as the view. Its report gives the shortest path to each broken rule in plain words. (When no rule breaks it also draws the chart.)
2. Replay that path on the real code. Each step of the path names a script; give `replay.py` the matching `FACTORY_STEPS` procedure names in order:

   ```sh
   python3 .claude/skills/verify-factory-stage-log/replay.py prepare launch publish published approved publish published
   ```

   Procedure names: `prepare`, `launch`, `launch design round`, `round`, `publish`, `publish visible`, `published`, `approved`, `merged`, `retired`, `abandoned`. `FAIL` before a name makes that procedure's next log write fail; `hand:<stage>` runs the printed command. Steps that log nothing (a commit, Ryan's Approve, the merge) have no word.
3. Decide:
   - The replay shows the same log as the path, and each step can really be run in that order (check the guard in the code the table above names): **a bug in the code.** Report it with the path. Do not edit the model, the rules or `known-findings.txt` to make it pass.
   - A step cannot happen in the code (a guard refuses it), or the replay logs something else: **the model is wrong.** Fix the action's guard in `FactoryStageLog.tla` from the code and say what was wrong.

## When the change is intended

- **A table changed** (`factory.yaml` edge, `FACTORY_STEPS` row): nothing to edit; `check.py` regenerates. If a rule in "The two rules" no longer states what the factory promises (a new stage, a procedure that should end elsewhere), change that invariant and its row above, and say in your report what the old and new wording are and where the change was decided.
- **A procedure's guard or a `factory_step` call changed:** edit that action in `FactoryStageLog.tla` so each conjunct still points at code. One procedure run is one action; `publish` and `retire` are two actions each because they can stop between their two `factory_step` calls.
- **A known finding is fixed:** its lines print `GONE`. Delete exactly those lines from `known-findings.txt`.
- Then run both, and require `mutants.py` to exit 0:

  ```sh
  python3 .claude/skills/verify-factory-stage-log/check.py
  python3 .claude/skills/verify-factory-stage-log/mutants.py
  ```

  `mutants.py` (about 20 seconds) breaks the code in memory once per rule and requires `check` to catch each break. A `MISSED` line means that rule can no longer fail: fix the model or the rule, or replace the mutant in `MUTANTS` if the row it removed no longer exists.
- Move the sync commit above to the new commit only after you have read the diff of the covered files since the old one and confirmed each row of the table still describes the code.

## Known findings at the sync commit

All three were replayed on the real code with `replay.py`. They are open; the code was not changed.

- **A. After `approved`, a republish or fix round is not logged.** `closeout.py approved <ticket>` logs `integrate`. If the printed `gh pr merge` then fails and the build is published again (closeout.md: "trial failed; resolve and publish again") or sent back as a fix round, `FACTORY_STEPS` has no row for `publish`, `publish visible`, `published` or `round` at `integrate`, so nothing is logged. The log and docket say `integrate` while the pull request waits for a new Approve; the finished log reads `merge-approval → integrate → close-out` with the second publish and approval missing. `factory.yaml` has no edge out of `integrate` except `close-out`, so the fix needs a factory decision, not only table rows. Replay: `prepare launch publish published approved publish published`.
- **B. A fix round after publish's gates pass but before the pull request is posted is not logged.** No `('round', 'publish')` row, and no edge from `publish` back to `build`. The log says `publish` while the builder is fixing. Replay: `prepare launch publish round`.
- **C. One failed log write silences the rest of the build's log.** `factory_step` returns at the first failed write and prints a command for that one stage; the later stages of the same procedure are dropped. After the coordinator runs the printed command as `SKILL.md` says, the log is one or more stages behind, every later procedure finds no row for that stage and logs nothing, and the ticket's next `prepare` logs an off-graph step such as `select → select`. Replay: `FAIL prepare hand:select launch publish published approved merged retired prepare`.

## Scope

Checked: every order of the actions above for one ticket, up to 2 builds on it and at most 1 failed log write (358 and 1,716 states).

Assumed, not checked:
- The coordinator logs nothing by hand except a printed command, and runs it before the next procedure.
- `approved <ticket>` runs only while the pull request waits for Approve or was already verified; no fix round or publish after the merge; a build is retired only after it launched.
- Each action's guard matches its procedure's real checks. These are hand-written from the code in the table.

Not covered:
- The docket stage against the log, and the half-written retry in `loop_record._append_entry`.
- Two procedures at once on one ticket (`factory_step` reads the stage before it takes the loop lock).
- Events (`fallback`, `recovery`, `hold`, `needs-coordinator`), `launch.py resume` and `brief`, the tally arithmetic.
- The other state tables: `LIFECYCLE` and `STARTUP` in `launch.py`, `QUEUE` in `merge_queue.py`, `PLANS` in `closeout.py`.
- Whether an approval is real: `require_approval` and the pinned merge command.
- Builds prepared before the factory (no stage log), and the `--also` tickets of a build.
