# Review: sk-xr6.116 at 1020f75b (base 2dd95f4a)

## Spec
- `research_note_commits` runs only for `--review` with a branch that has commits since Base SHA. It accepts only `A`/`M` paths under `notes/`, each a regular file byte-identical to the main checkout's copy. Anything else refuses by name. The branch is archived (`archive_design_branch`, tip pinned), not deleted. Unchanged builds and PR-based builds take their old paths. The four cases are tested on real repos. No findings.

## Standards
- Reuses the design-round archive. The plan filter and result text extend the mockups case. No findings.

## Risk
- Retire for real builds is unchanged, and the merge path is untouched. A note deleted on the branch refuses, which is the conservative choice.

Verdict: pass.
