# sk-biw, step 1: dispatch guides

Committed as `690a4eb1` on `docs/sk-biw-1-new-guides`. The owner’s guides now live in `skills/dispatch/SKILL.md` and `skills/dispatch/builder.md`. Removed the five retired procedure pages and updated active prose that sent readers to them. `closeout.md` remains for builds already on the old scripts. No scripts, factory files, or ticket records changed.

`python3 scripts/check.py` reported zero errors. Compared the guides with the owner’s copies, checked the active dispatch link targets and anchors, and ran `git diff --check`. No live build or full suite run.

To try it, open `skills/dispatch/SKILL.md` on the branch and follow **Start** to the builder guide. A new brief starts with that guide; neither path calls the old launcher.

`brief-template.md` remains unlinked as agreed. Step 2 needs to account for `test_try_it_brief.py` and `test_closeout.py` as well as the launcher and its tests: both retained test modules read the template directly. The untouched `coordinator-start` resume prompt and `closeout.py` diagnostic still name `recovery.md`.
