# sk-04s.20, round 2

Same guide and build as `builds/sk-04s.20/brief.md`. Review found two things to fix. Commit on the same branch, update `builds/sk-04s.20/report.md`, and send the report again.

1. `skills/dispatch/SKILL.md:42` now says "recording the wait as described above", but nothing above that line in SKILL.md describes waits. Point to `tickets` → **Owner asks** instead, where both modes are described.
2. `skills/dispatch/chat.md`'s last paragraph dropped "sets Go" entirely: "Only the owner sets limits, …". Unswitched projects still have Go, so this removes an owner-only rule there. Use the same wording as issue-chat.md: "Only the owner sets Go in unswitched projects, sets limits, …".

Everything else passed review. Leave `ask.py` alone; I'll file it as a follow-up.
