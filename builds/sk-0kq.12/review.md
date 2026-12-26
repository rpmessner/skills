# Review: sk-0kq.12 at 21f0904

## Round 1
- All seven runner workers change from pi to claude and keep their tier and effort: recovery, reviewer, briefer, answerer and follow-up on Opus 5.5 high; writer and presenter on Haiku 5.5 medium.
- Each worker carries its own `x-house.fallback` list of agy models. `launch_worker` uses only that list, refuses when it runs out, and never falls back to Codex. Ordinary workers keep the complex fallback. `factory.yaml` is unchanged, so foreman's runner keeps running.
- **Finding, round 1:** the ticket's live start was never run; tests used stubs. Sent back for live probes.


## Round 2 (live starts)
- **Claude Code:** `launch.py worker writer … --scratch` started t840 on `claude --model claude-haiku-5-5 --permission-mode auto --effort medium`. It read the packet and wrote `PROBE-OK`.
- **agy:** with a scratch `limited.json` that marks Haiku limited, the launcher picked `gemini-4-neon-medium` (t842). It answered `AGY-OK`. The real `limited.json` was untouched.
- **Trust prompt:** a claude worker in a folder Claude Code hasn't trusted stops on the dialog. The coordinator checked `~/.claude.json`: the skills, docket, dotfiles, form-engine and foreman main checkouts are all trusted. The runner's workers start there, so nothing blocks today. A newly onboarded repo has to be opened once in Claude Code first; noted in Merge Danger.
- **TDD:** the round-1 tests were written after the code; accepted, since the live probes now cover the behaviour.

Result: pass.
