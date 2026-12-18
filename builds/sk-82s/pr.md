## Summary

When a build's terminal is closed, `launch.py resume <ticket>` reopens the build's own session in a new terminal and records it. go-state, the stop hook and close-out then follow the live build. Until now, builds resumed by hand kept their old terminal in loop.md and were flagged as stopped while they worked (docket's builds after their tabs were closed).

```text
launch.py resume <ticket>
  refuse: recorded terminal still live | no session id | parked | stop instruction pending
  session id  <- finished terminal's screen ("pi --session <id>" | "agy --conversation=<id>")
              <- else Pi session dir / agy conversation_summaries.db, newest for this worktree
  agy: install_agy_guard(worktree)
  hc run --outlive-parent … ticket=<id> herdr.space=<build name>
     pi  --model <model> --session <id>
     agy --settings {trustedWorkspaces} --model <model> --conversation <id> --dangerously-skip-permissions
  loop.md: - Previous terminal: <old>   - Terminal: <new>

loop_record.py update <ticket> --terminal <address>    # for a build already resumed by hand
  checks: live, ticket=<id> label, worktree cwd, not issue-chat/scratch, not a self build
```

`restart` and `round` are unchanged. go-state needed no change: its unreported check already reads `Terminal`.

Tickets: sk-82s

## Evidence

- **Before:** docket's resumed builds (for example docket-vbl: loop.md said t2kr, the build ran in t2nr) were flagged as unreported, and the stop hook kept blocking.
- **After:**
  - Live scratch agy build `t2ps`: after turn 1 it was killed, and `launch.py resume` started `t2pt` with `--conversation <id>`, `herdr.space`, `ticket=` and the guard installed. `hc wait t2pt` returned, the worktree stayed clean, and `docket doc show loop` showed `previous_terminal: t2ps, terminal: t2pt`.
  - Tests:
    - `test_launch.py`: Pi resume from the screen, agy resume with guard, both store fallbacks, and the refusals.
    - `test_loop_record.py`: `--terminal`, repeated resumes, validation, and real `docket doc show loop`.
    - `test_go_state.py`: unreported follows the resumed terminal.
  - Full suite, Python 3.9 and `check.py` pass (gates).

Not verified live: Pi resume (fakes only; Pi models are limited today).

Held: one line each in `launch.md` and `recovery.md`, waiting for live wording tests after a Pi reset (the owner's hold). The text is saved on the ticket.

Minor, open:
- Resuming twice while the first finished terminal is still listed under the same name hits `name in use`, the same limit as `restart` and `round`.
- The store fallback picks the newest conversation for the worktree, which could be wrong if someone else ran agy in that worktree.

## Merge Danger

**Door:** two-way

**Blast Radius:** small. A new verb plus a new `loop_record` option. Existing launches are unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
