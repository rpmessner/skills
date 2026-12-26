# sk-gmv.4 report: stopped at the first check, nothing deleted

Status: **partial. Stopped by the brief's first check.** No file in `worktree_sweep.py`, its tests or `recovery.md` was changed. No commit was made. No gates were run.

## Check result: `git worktree list` (read-only)

The brief says every build worktree should be under `<repo>-worktrees/`, and that any repo with old sibling worktrees that still need the move means stop and report without deleting. Four of the five repos still have such siblings:

| Repo | Worktrees | Under `<repo>-worktrees/` | Outside it |
|---|---:|---:|---:|
| skills (`~/dev/utils/skills`) | 8 | 5 | 2 |
| docket (`~/dev/utils/docket`) | 90 | 0 | 90 (one is a prunable scratchpad entry under `/tmp`) |
| dotfiles (`~/dev/dotfiles`) | 21 | 0 | 20 |
| foreman (`~/dev/utils/foreman`) | 2 | 1 | 1 (the main checkout) |
| form-engine (`~/dev/music/form-engine`) | 16 | 1 | 14 (plus the main checkout) |

Outside `<repo>-worktrees/`:

- **skills:** `~/dev/utils/ownercheck` (`chore/sk-3k1-owner-checks`), `~/dev/utils/xr67-runner-spec` (`docs/sk-xr6.7-runner-spec`).
- **docket:** `~/dev/utils/docket-*` (about 80 entries) and `~/dev/utils/{fitcontext,narrowfoot,openbuild,pickfailsendback,slotproof,unreadstate}`. The full list is in `git -C ~/dev/utils/docket worktree list`.
- **dotfiles:** `~/dev/dotfiles-*` (20 entries, including `dotfiles-docket`).
- **form-engine:** `~/dev/music/fe-*` (14 entries).

The first repos in the brief's check list are skills, docket, dotfiles, foreman and form-engine. Form-engine's coordinator address is `t801` (from `docket coordinator --json`), so the path is `~/dev/music/form-engine`.

## Why this blocks the deletion

The ticket's own condition (`builds/sk-gmv.2/report.md`, item 2) is that every tracked repo has been swept with `--move`, or the owner says the move is no longer needed. Neither holds. The `--move` path is the only code that migrates these siblings. Deleting it now would leave about 130 worktrees that never get migrated, and it cannot be undone from this branch.

## Question for the coordinator

Is the move still needed? Options:

1. **Keep the ticket blocked** until a `--move` run has migrated the siblings (owner-run, coordinators idle, after reviewing a fresh dry-run preview). Recommended, and the default that matches the brief.
2. **Owner says the move is no longer needed.** Then I can do the deletion as briefed. I would still want the owner to confirm that these siblings are abandoned, since some (docket's `docket-workbranch*`, `docket-nwi.15-slot-model`, `docket-xg4.41-unread-state`) are unmerged work branches.

I did not run `--apply` or `--move`, and I did not remove any worktree.

## Not done

- Deleting `move_tree`, `pi_rewrites`, `brief_rewrite`, `dependent_rewrites`, `FileRewrite`, `has_agy_conversation`, `MigrationRefused`, `write_file`, the `--move` option, their tests, and the `recovery.md` line (`recovery.md:48-58`).
- The caller check, the dispatch suite on both Pythons, and the `closeout.py gate` run.

## Review notes

Not run. Nothing changed.

## Commit SHA(s)

None. Branch `chore/sk-gmv.4-delete-worktree-move` is at `afbb56ef`, the base.

## Gate output

Not run.
