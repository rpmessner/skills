# Review: sk-4v2.1 at d192ac0

## Spec
- **Writers:** `loop_record.scrub_home()` writes the home folder as `~`, only at path boundaries (`/home/mex` stays as it is). Stage, check and event `reason`/`evidence` go through it, and so does every `launch.note()` line. Red first: two `test_loop_record` tests and the step-up test failed before the change.
- **Readers:** the existing readers already accepted both forms. One bug was fixed: the step-up recovery guard compared the raw stored line with the expanded Brief, so a `~` record never matched and a refused recovery could be retried. It now expands first, tested in both forms.
- **Cleanup:** `tilde_records.py`, dry run by default. It rewrites a record only when scrubbing gives exactly the committed bytes, using `sync-main`'s own `scrub`, so "committed" means what publish means. Dry runs: docket rewrite 715, untouched 26; skills rewrite 0, untouched 26.

## Script rule (build-the-lever)
- A new script is allowed for strict validation and heavy parsing: it compares hundreds of files byte for byte, and must change only files whose home path is the sole difference. Accepted.
- It's a one-time job, so once it has run on every checkout (docket, skills, dotfiles, form-engine, the work Mac's), it should be deleted, the same reasoning sk-gmv.4 applied to `--move`. Follow-up to file at merge.

## Standards and risk
- Small and Python 3.9 compatible. Writes stay inside the existing locked appends. Docket reads the stage log as opaque strings.
- Not run: `--apply` on real checkouts, as the brief ruled out. The coordinator runs it after merge.

Result: pass.

## Round note (coordinator, merge of main)
- PR 383 conflicted with main in `recovery.md`: sk-gmv.4 replaced the move paragraphs with a `Moved from` note. Kept main's text plus this branch's `tilde_records.py` paragraph. `check.py` passes. Pass.
