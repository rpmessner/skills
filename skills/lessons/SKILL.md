---
name: lessons
description: Use when the user corrects a mistake or repeats an instruction you missed.
---

<!-- house: own; moved from the Lessons section of verify-before-claiming (2026-10-16); rewritten on foreman, check first (2026-11-16); sk-biw replaced check-first guidance with Build it into the tool -->

# Lessons

Fix what the user pointed at first, then fix or remove the cause once. If they changed their mind, save the new preference in the repo's `AGENTS.md` or relevant skill instead.

Harness-private memory is not a place for rules (vendor lock-in). If you encounter a rule in an existing memory file, report it as a candidate to move into the repo; leave the file untouched.

1. **Name it** in one line: what you did, what the user wanted, and what made the wrong move look right.
2. **Check for a repeat.** Search all of these for the key word:
   - lesson tickets: `grep -l '"lesson"' tickets/*.md`, then `$TICKETS show <id>` (select `$TICKETS` per the `tickets` skill)
   - prose: the repo’s `AGENTS.md` and the skill that applied

   If the instruction already existed, find why it did not help instead of repeating it.
3. **Propose a fix.** Follow **Build it into the tool** in `~/dev/AGENTS.md`. Fix or remove the cause rather than adding a script, check, or hook. For a missing capability, propose the change in the tool that owns it. If existing instructions are wrong or unclear, rewrite them in place; don't append a dated rule. Add a rule, check, or guard only when the owner asks for one.
4. **Act.** Fix the cause if it is in scope and in files you own, and verify against the original mistake. Otherwise report the proposed fix.
5. **File a lesson ticket only if** the mistake cost the owner real time or happened again. Follow the `tickets` skill and file where the fix belongs (`--type chore --labels lesson`); say whether the fix was made and how to verify it.

Done when you've told the user the verified or proposed fix, with the ticket ID if one was filed.

For a repo-wide sweep of repeated mistakes, the user runs `correct`.
