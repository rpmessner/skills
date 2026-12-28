# sk-xr6.116 report: retire --review archives note-only research branches

## Summary

`closeout.py retire <ticket> --review` now succeeds for an accepted research build whose branch holds only commits that add or change notes under `notes/`, each byte-identical to the copy in the main checkout. That branch is archived as `archive/<branch>` (numeric suffix if taken) instead of deleted. Any other changed path, or a note that differs from the main copy, refuses retire and names the path. Retire for real builds is unchanged: unmerged code still refuses, and the merge path (`approved`, `require_approval`) is untouched. `closeout.md` Research results now says whether builds should commit notes and what retire does with them.

## Changed

- `skills/dispatch/scripts/closeout.py` (commit `970b5a33`): `check_retire` runs a new `research_note_commits(a)` for `--review` builds with a branch and commits since Base SHA. It refuses any non-`notes/` path, and any note that is missing from the main checkout, a symlink, or byte-different from the main copy. It records `a.tip` so `archive_design_branch` can refuse if the branch moves. `remove_branch` archives instead of deleting when `a.research_notes` is set. The result message reads `archived as <name>`.
- `skills/dispatch/scripts/test_research_retire.py` (new, `970b5a33`): four cases on real git repos in a temp dir.
- `skills/dispatch/closeout.md` (commit `1020f75b`): a paragraph under Research results stating that research builds may commit notes under `notes/`, what retire does with them, and when it refuses.

## Evidence

- Four new cases, `cd skills/dispatch/scripts && python3 -m unittest -v test_research_retire`: 4 tests OK. Covered: two note-only commits identical to the main copy (branch archived as `archive/feat/demo`, tree removed); a commit touching `code` (refused by name); a note differing from the main copy (refused by name); no commits (retires without changes, as before).
- Gates, run once as a single `closeout.py gate sk-xr6.116 --gate-timeout 5400` call with all eight `--gate` commands, from `~/dev/utils/skills`. HEAD at the run: `1020f75b`. Result: `check_gate sk-xr6.116: ok`, `gates fix/sk-xr6.116-research-retire: ok`, exit 0. The script is `/tmp/claude-1000/s/004044475301/scratchpad/gates-sk-xr6.116.sh`. Gate commands, in order:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- Only one recording run was made, not one run plus a second per-command recording, since both forms run the same commands at the same HEAD.
- Working tree clean at `1020f75b`.

## Review notes

Standards, Spec and Risk reviewed inline on `2dd95f4a..1020f75b`. The new branch in `check_retire` only fires for `--review` (research-only flag, documented as "retire a research build"). A PR-based build never reaches it, so its `merged_pull` path is unchanged. No Critical or Important findings.

Judgment call for you to confirm: "a note" means a path under `notes/` that is byte-identical to the main-checkout copy. I did not use the review question's evidence paths, because I could not verify the real docket question shape from a build.

Research-brief wording: `factory/workers/builder/worker.md`, `brief-template.md` and `launch.py` have no research-specific note-writing text (grep found nothing relevant), so I changed only `closeout.md`. If builds need explicit guidance on committing notes, that is a follow-up in the launch templates, which I did not touch.

## Merge Danger

- `test_closeout.test_approved_names_blockers_from_a_nonzero_verdict` errored once in a failfast run of `test_closeout` under load: a `launch.py prepare` subprocess hit its 10-second timeout. The same test on base `2dd95f4a` in a scratch worktree failed the same way, so the failure predates this change. The full gate run at `1020f75b` passed the dispatch suite, which includes `test_closeout`. This test looks load-sensitive, not deterministic; I did not chase it further and did not touch the approved path.
- Archive names: a second retire on the same branch name picks `archive/<branch>-N`. Existing archives are not overwritten, but the name is determined at retire time.
- Sibling work (sk-04s.5/.10/.11/.12, sk-xr6.115) edits `closeout.py` and `test_closeout`. This diff touches `check_retire`, `remove_branch`, `execute` result text and adds `research_note_commits`. Expect merge conflicts if those land first.
- Nothing pushed, no PR opened, no ticket status changed.

## Remaining work

- Coordinator decision: whether builds need research note-commit wording in the launch templates (see Review notes).
- Confirm the `approved` test is load-sensitive rather than broken on base.
