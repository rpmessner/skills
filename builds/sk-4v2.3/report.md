# sk-4v2.3 report: stop committing pictures with build records

Commit: 7596f1bd5e6c751b0d156444fdee180356419aa3 on feat/sk-4v2.3-pictures-pr-assets (base eb49bd1d).

## What changed
- Cause: `managed()` in `skills/dispatch/scripts/sync-main.py` excluded only `builds/<t>/evidence/`. A picture in any other build folder (docket's are `builds/<t>/after/*.png` and similar) counted as a record. `build_records` (code PR documents step) and `local_records` (records PR) both rely on `managed()`, so both carried it.
- Fix: `managed()` now treats `.png .jpg .jpeg .gif .webp` (any case) anywhere under `builds/` as unmanaged. `.gitignore` gains `builds/**/*.{png,jpg,jpeg,gif,webp}`.
- Upload path unchanged: pictures listed in `evidence/manifest.json` go to `pr-assets` via `prepare_pictures` and are linked by full commit SHA in the PR body. A failed upload raises before anything is committed; there is no fallback to committing the file.
- `closeout.md`: new "Where pictures live" paragraph.
- Private pictures: leave them out of `evidence/manifest.json`. They stay local and are never uploaded or committed. `local_design_pictures = true` path (`design-images`, `.pi/design/`) untouched.

## Measurements (tracked pictures, read-only)
- skills: 3 PNGs, 1,464,009 bytes (all `builds/sk-fol.1/evidence/`).
- docket: 569 PNGs, 112,855,785 bytes (about 112 of 125 MB), under `builds/<t>/<subfolder>/`, not `evidence/`. This is why they still rode records PRs.
- History not rewritten.

## Evidence
- Red first: `test_pictures_are_not_managed_anywhere_under_builds`, `test_publish_never_stages_pictures_from_build_folders`, `test_published_picture_gets_pr_assets_url_and_no_commit` and `test_records` (extended with `after/shot.png`, `shot.JPG`) all failed before the fix; all pass after.
- Gate, from ~/dev/utils/skills: `closeout.py gate sk-4v2.3 --gate-timeout 5400` with the 8 commands in the brief, in order. Exit 0, "gates feat/sk-4v2.3-pictures-pr-assets: ok" at HEAD 7596f1bd. Gate terminal t83g (exited; `hc wait` returned 0).

## Review notes
- Standards: one function edit, data-driven suffix tuple, no cleanup beyond scope.
- Spec: covers the code-PR and records-PR paths, full-SHA links, no fallback on failed upload, local design pictures kept. Not verified against a live GitHub PR; tests use the local-remote fixture. No rendered PR body change, so no browser check.
- Risk: pictures are now unmanaged for `sync-main` too, so a picture already on the work branch (docket history) that collides with a local file will be refused like `evidence/` files are, rather than synced. Existing history is untouched. Already-tracked pictures stay tracked; `.gitignore` does not untrack them.
- Merge: PR 377 touches `closeout.py` only; this build edits `sync-main.py`, so no overlap expected.

## Remaining / for the coordinator
- Optional follow-up: docket's repo is read-only for me; its 569 tracked pictures stay in history.
- Test terminal: t83g (gate, already exited). No other terminals started.
