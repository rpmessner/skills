# sk-0kq.12 round 2: live worker starts

Both live probes worked. One gap turned up: a Claude Code worker stops on a trust dialog in a folder it hasn't seen. No code changed, so I did not rerun the gates (they passed at 21f09046).

## 1. Live Claude Code start (writer, Haiku)
- Setup: scratch repo `/var/tmp/sk-0kq.12-probe/repo`, scratch `XDG_STATE_HOME`. I ran the real path `launch.py worker writer sk-0kq.12 --scratch --packet <packet>` from that repo, with the parent terminal t82s.
- Receipt: `{"address": "t840", "worker": "writer", "harness": "claude", "model": "claude-haiku-5-5", "round": 1, "timeout_seconds": 600}`.
- Terminal t840's argv (from `hc kill`) was `env claude --model claude-haiku-5-5 --permission-mode auto --effort medium <prompt + packet line>`, with labels `ticket=sk-0kq.12` and `scratch=1`.
- Packet: it asked for the line `PROBE-OK` to be written to `/var/tmp/sk-0kq.12-probe/result.txt`. The result file contained `PROBE-OK`, so the worker read the packet and wrote its result.
- **Finding:** the worker first stopped on Claude Code's "Trust this folder?" dialog for the scratch repo (herdr status `blocked`). `launch_worker` does not record folder trust for claude workers. Builds do record it, but only for their worktrees, and models.md says never for a main checkout.
  - I answered the dialog by hand in my own terminal (Down, Enter) and the worker then ran.
  - If the runner starts a claude worker in a main checkout Claude Code hasn't trusted yet, it blocks the same way. Checkouts Ryan has used interactively are probably trusted already. I did not check that.
  - I did not change this. It conflicts with the "never record trust for a main checkout" rule, so it needs a decision: pre-trust the runner's cwd, or accept it and document it. A fix is out of scope for this ticket unless Ryan says so.
- Stopped with `hc kill t840`.

## 2. Live agy start (medium tier)
- Scratch `limited.json` held only `claude:claude-haiku-5-5`, so the real launcher chose agy: `{"address": "t842", "worker": "writer", "harness": "agy", "model": "gemini-4-neon-medium", ...}`. The real `~/.local/state/dispatch/limited.json` was never touched.
- Terminal t842's argv: `agy --settings {"trustedWorkspaces":["/var/tmp/sk-0kq.12-probe/repo"]} --model gemini-4-neon-medium --effort medium --dangerously-skip-permissions -i <prompt>`.
- The TUI showed `Antigravity CLI 1.6.4 … Gemini Neon (Medium)`. Given a one-line packet, it read the file and answered `AGY-OK`. No quota error and no trust dialog.
- Stopped with `hc kill t842`.

## 3. Argv
Both argvs are correct, so no fix or new test was needed.

## Cleanup and open items
- Terminals started: t840 and t842, both killed. t83d from round 1 had already exited.
- `/var/tmp/sk-0kq.12-probe` was deleted.
- Open: the claude trust dialog decision above. The `check_factory` validation of `x-house.fallback` is sk-0kq.13.
- I haven't checked whether agy is still limited in the real state. It answered a prompt just now, so the three agy marks in the real `limited.json` may be stale. I did not clear them.
