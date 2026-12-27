## Summary

`closeout.py retire <ticket> --review` now retires an accepted research build whose branch holds only note commits. Every changed path must be under `notes/` and byte-identical to the copy `docket review report` read from the main checkout. The branch is archived as `archive/<branch>`, not deleted. Anything else on the branch refuses retire, naming the path (sk-xr6.116).

```
closeout.py
  check_retire: --review with a branch and commits → research_note_commits(a)
+ research_note_commits: diff Base SHA..tip; only A/M under notes/; each blob == main checkout copy
  remove_branch: research notes → archive_design_branch (tip pinned), else delete as before
closeout.md  Research results: builds may commit notes under notes/; what retire does with them
```

## Evidence

- On 2026-12-26 docket's coordinator found `retire docket-std --review` refused. The research build had committed its note on its branch, which has no PR. The note had already been reported and copied to the main checkout.
- `test_research_retire` covers four cases on real git repos:
  - note-only commits matching the main copy → retired, and the branch is archived;
  - a commit touching code → refused, naming the path;
  - a note differing from the main copy → refused, naming the note;
  - no commits → unchanged.
- All eight repo gates pass at 1020f75b (`builds/sk-xr6.116/gates.json`).

## Merge Danger

**Door:** two-way. Only the `--review` retire path for branches with commits is new.

**Blast Radius:** research retires in every repo. Real builds, design rounds and the merge path are unchanged. Unreported work can't be dropped, because only byte-identical notes pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
