# sk-gmv.5: delete closeout capture validation

## What changed

One commit on `chore/sk-gmv.5-delete-captures`: `2d83d646 chore(sk-gmv.5): delete closeout capture validation` (3 files, 8 insertions, 333 deletions). No user-visible change; pictures still publish and reviewers see every picture in the PR.

Removed from `skills/dispatch/scripts/closeout.py`:
- `check_captures`, `capture_sections`, `check_capture_head`, `require_capture_ancestor`, `is_ancestor`, `capture_neutral`, `recapture_message`, and the `fnmatchcase` import they used.
- Their call sites: `check_publish` (`a.template` and the `check_captures` call), `documents()` (`check_capture_head`), `push()` (`check_captures`).
- The `push()` refusal `captured evidence needs the current base`. Not in the brief's list; see "Decisions for you" below.

Changed in `closeout.py`:
- `posted_body` no longer reads the stored `a.capture_base` / `a.capture_head` pins. It rewrites any `Captured: <oid> <oid>` line to the published `target head`. Docket still requires `Captured:` to name the head, so the rewrite stays.

Removed tests in `test_closeout.py`: `test_specified_manifest`, `test_specified_needs_evidence_for_each_ticket`, `test_design_manifest_checks_selected_changes`, `test_design_publish_names_source_removed_by_main_rename_into_tests`, `test_design_publish_refuses_unrelated_capture_head_with_same_tree`, `test_design_merge_changes_product_requires_recapture`, `test_named_design_publish`, `test_design_publish_still_stops_on_a_moved_base`. Trimmed: `test_design_publish` (kept the approval checks and the success path, dropped the body-format refusal loops), `test_work_capture` (kept the success path, dropped the refused-base half).

Removed from `skills/dispatch/closeout.md`: the sentences describing the capture ancestry and path refusals, and the "move on a build with captured evidence" stop. The `Captured:` SHA instruction stays.

## Kept, and why (brief: keep a helper if another path uses it)

- `publication_design`: sets `a.marked` and `a.design`, which decide the body location and pending state in `write_documents`, and gate the docket `check_posted_body`.
- `template_lines`: for marked bodies it skips fenced examples, so a `## Summary` inside an example is not counted as a real section. Removing it broke 3 tests in the first run; restored.
- `check_owner_names`, `capture_file_lines`, `capture_source_lines`, `added_capture_lines`: used by `prepare_pictures`, by `check_design_images` (`design-images`, kept per the brief), and imported by `skills/dispatch/scripts/file-design-question.py`.

`rg` for the deleted names across `skills scripts .claude pi`: no callers remain. The one `fnmatchcase` hit is `scripts/check.py`, an unrelated module.

## Evidence

- Closeout test module, `env -u XDG_STATE_HOME python3 -m unittest test_closeout` at the pre-commit tree: `Ran 371 tests ... OK`. The first run had 9 failures, all from the `template_lines` removal; fixed as above, rerun green.
- Gate receipt: `closeout.py gate sk-gmv.5` in terminal `t81d` (label `ticket=sk-gmv.5`, `scratch=1`), `XDG_STATE_HOME` unset, `--gate-timeout 5400`. Output: `check_gate sk-gmv.5: ok` and `gates chore/sk-gmv.5-delete-captures: ok`. Receipt `builds/sk-gmv.5/gates.json`: tip `2d83d6466a59c3363364b99b721a3ba5ae7651cf`, all 8 gates exit 0.

Gate command list, in order (passing HEAD `2d83d646`):
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

## Review notes

- Standards: house style kept (no new abstractions; the regex in `posted_body` replaces a string match with the same shape).
- Spec: the brief's list is deleted except the helpers kept above. Gates, merge approval, design-images, the review evidence check and docket's `check_posted_body` are untouched.
- Risk (publish flow, wire format): the `Captured:` line sent to GitHub is now rewritten by pattern, not by the stored pin. Docket's `check-body` still gates it. No concurrency or persistence change.
- Open, behaviour change: a marked or picture-bearing build whose base moves no longer stops with `captured evidence needs the current base`. It merges the new base and reruns the gates, as unmarked builds already do. Pictures are pinned to `pr-assets`, not the base, so they are unaffected, but a reviewer must still check the pictures match the final head (the owner accepted this risk when choosing the deletion).
- Nit, left alone: `publication_design` still prints `check screenshots manually` for a legacy build with no Design line. Accurate for the human reviewer; not a validation.

## Decisions for you

1. The base-move refusal for captured evidence (`push()`). I removed it as a capture call site. If you want it kept as a standalone freshness rule, say so and I will restore it; it would be a one-line change.

## Remaining work

None in scope. Ticket status untouched (coordinator owns it). No new tickets filed.

Discovered, not filed: `publication_design` and `template_lines` each carry a non-capture role, so a later pass that deletes the marked-body template path needs to re-check both.

## Try it

Not user-facing. No preview, no walkthrough.

## Child sessions

Gate terminal `t81d` (name `gate-sk-gmv5`, labels `ticket=sk-gmv.5`, `scratch=1`) finished; left for retirement. No other children started.
