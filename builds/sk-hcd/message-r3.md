# sk-hcd: dotfiles coordinator review (t803, 2026-12-26)

Copied from t803's note ~/dev/dotfiles/notes/2026-12-26-message-sk-hcd-dotfiles-review.md (dotfiles also filed dot-sz3 for an owner-chat guard gap that exists today).


From the dotfiles coordinator, 2026-12-26. This is a review only: nothing has been filed, no code has moved and Go is unchanged.

## Which hooks and services name these scripts

All of them match on a path or on the script's file name, so a move that changes either breaks them without any error message.

| Row | Dotfiles caller | How it names the script | What must change in the same step |
|---|---|---|---|
| 2 `go-state.py` | `agents/claude-hooks/stalled-go.py:62` (`go_state()`) | Fixed path `~/.claude/skills/dispatch/scripts/go-state.py`. Accepts exit codes 0, 3 and 4. Reads `stale_holds[].reason`, `age_minutes` and `unreported[].report`. | The new docket command must keep those exit codes and that JSON shape, or `stalled-go.py` changes with it. Until then the forwarding script stays at that exact path: a missing file only logs "go-state.py check unavailable" and the Stop hook stops reporting stale holds and unreported builds, with nothing failing. The fixture in `test_stalled_go.py:31` and the text in `AGENTS.md:218,222` change in the same PR. |
| 2 and 6 | `services/dispatch-recheck/` (unit, plist, `service.sh:9`, `test_service.py`). `task doctor` checks it (`Taskfile.dist.yml:169`). | Runs `~/.agents/skills/dispatch/scripts/recheck.py`. That script finds `go-state.py` next to itself (`recheck.py:290` `--go-state` default) and runs `import model_fallback` (`recheck.py:18`). | Row 2: the forwarding `go-state.py` must sit next to `recheck.py`, or `recheck.py` must pass the docket command. Row 6: moving `model_fallback.py` into a package breaks `recheck.py`'s import, so the installed service crash-loops. Either `recheck.py` changes in the row 6 PR, or recheck is deleted first. The audit deletes `recheck.py` once the runner wakes coordinators. When that happens, dotfiles retires the service, its task and its doctor check in one ticket, and the service must be uninstalled from both machines before `recheck.py` is removed. |
| 1 `ask.py` | `removal-check.py` `unsafe_step()` (lines 250–270) and the cheap filter at line 612 | Matches the file name `ask.py` with `step`, to require literal `--machine` and `--run` values | Add the docket verb to `unsafe_step()` and to the line 612 filter **before** callers switch. Otherwise a step filed through docket skips the literal-value check. |
| 1 `ask.py` | `role_commands.py:78` | Refuses `docket step create` for owner chat. `ask.py step` is allowed, because owner chat files steps through it. | If the docket command is just `docket step create`, owner chat can no longer file steps. Docket needs a separate verb for owner chat's step, or the guard needs a rule for exactly which docket step forms owner chat may run. |
| 1 `instruct.py` | `role_commands.py:199` `instruction_write()`, `removal-check.py:617` filter | Matches the file name `instruct.py` with `new`, `outcome` or `stop` | Add the docket verb to both places **before** callers switch. Otherwise any session can write instruction outcomes. |
| 3 and 4 `launch.py`, `closeout.py` | `role_commands.py:14-15` `SCRIPTS`, `removal-check.py:618` filter, `test_roles.py:144-146` | Matches each file name plus a subcommand to refuse build and close-out actions for owner chat | Every subcommand that moves, such as slot and `records`, needs its docket form in the owner chat refusal in the same step. |
| close-out paths | `AGENTS.md:112,115` name `closeout.py approved` and `loop_record.py event`. Skills' `verify-merge-approval` names the dotfiles merge guard. | Text only | Update the text in the same PR as the move. |
| outside the rows | `aliases:233-248` `coord` calls `coordinator-start` from PATH | PATH | Nothing to change while `coordinator-start` stays in skills. I agree it should stay. |

The file `merge-approval.py` names none of these scripts. It reads `docket pull show` and `docket pull checkout`, so rows 1–6 leave it alone.

## Can the owner-record guards accept docket commands in place of `ask.py` and `instruct.py`?

Yes, under three conditions:

1. **Docket publishes the verb names in `docket contract --json`**, as it already does for `guard_paths_keys`. Then `task docket:declare-guard` refuses a docket the guard can't read, which is what happened with the `settings` key (docket-n0r.2, recorded on dot-rqr).
2. **Dotfiles ships the guard rule first**, and the old file-name rule stays until no caller uses `ask.py` or `instruct.py`. The guards can match both forms at once, so no step needs both repos to land at the same moment.
3. **Instruction writing stays a guard check.** Herdr identity lives in the hook (`coordinator.identity`), and docket must work without Herdr. So docket should not try to decide who may write instructions. Docket gives the verb and the guard decides who may run it.

## What I would refuse, reorder or split

- **Split row 1.** `instruct.py` and `ask.py` touch different guard rules: instruction writing versus step literals and owner chat's step permission. `file-design-question.py` touches no dotfiles guard. Make them three docket tickets with three matching dotfiles tickets. One combined move would need to change all of those guard rules in a single PR.
- **Reorder within each docket move**, so that the order is: docket ships the verb and contract key, then the dotfiles guard accepts both forms, then skills switches callers and leaves a forwarding script, then dotfiles drops the old name, then skills deletes the forwarding script. The proposal skips the dotfiles step. Without it, a skills switch opens a gap in the guards: steps without literal values, and instruction outcomes written by anyone.
- **Row 2 waits on the Stop hook contract.** Docket's `go-state` command keeps the JSON fields and exit codes above, or `stalled-go.py` changes in the same PR as the forwarding script. Better still, `stalled-go.py` calls the docket command directly, which removes the `~/.claude/skills` path dependency.
- **Do not start row 6 until recheck is settled.** Delete `recheck.py` and retire the dotfiles service first, or make row 6 update `recheck.py`'s import.
- **Refuse nothing.** I agree that the gate runner and `coordinator-start` should stay in skills.

## Found while reading: an owner chat gap that exists today

`role_commands.py:14` lists `launch.py` `prepare`, `fill`, `start`, `round` and `design`, but not `go`, `restart`, `resume` or `fallback` (`launch.py:3322-3348`). For `closeout.py` it lists `publish`, `retire`, `records`, `install` and `regate`, but not `tip-merge` or `gate`. As a result, owner chat can start a build with `launch.py go` even though `AGENTS.md` says that role is refused build launches. This hole has nothing to do with sk-hcd. Dotfiles should fix it before rows 3 and 4 move those subcommands. Filed as dot-sz3 (Backlog, waiting for Go).
