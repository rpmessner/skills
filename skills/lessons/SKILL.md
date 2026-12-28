---
name: lessons
description: "Use when the user corrects you, says something you did or claimed was wrong, or repeats an instruction you missed; records the cause and proposed fix in a lesson ticket."
---

<!-- house: own; moved from the Lessons section of verify-before-claiming (2026-10-16); rewritten on foreman, check first (2026-11-16); sk-biw replaced check-first guidance with Build it into the tool -->

# Lessons

Every user correction is a lesson. Fix what the user pointed at first, then do these steps before your next task. If the user changed their mind rather than caught a mistake, it is not a lesson: save the new preference where the repo keeps them (its AGENTS.md or the relevant skill) so it does not come back as a correction.

Harness-private memory is not a place for rules (vendor lock-in). If you encounter a rule in an existing memory file, report it as a candidate to move into the repo; leave the file untouched.

1. **Name it** in one line: what you did, what the user wanted, and what made the wrong move look right.
2. **Check for a repeat.** Search all of these for the key word:
   - lesson tickets: `grep -l '"lesson"' tickets/*.md`, then `$TICKETS show <id>` (select `$TICKETS` per the `tickets` skill)
   - prose: the repo’s `AGENTS.md` and the skill that applied

   If the instruction already existed, find why it did not help instead of repeating it.
3. **Propose a fix.** Follow **Build it into the tool** in `~/dev/AGENTS.md`. Fix or remove the cause rather than adding a script, check, or hook. For a missing capability, propose the change in the tool that owns it. If existing instructions are wrong or unclear, rewrite them in place; don't append a dated rule. Add a rule, check, or guard only when the owner asks for one.
4. **Act.** Make the fix if it is in scope and in files you own; verify it against the original mistake. Otherwise file the proposed fix.
5. **Record** a lesson ticket in the repo where the fix belongs. On docket, follow `tickets` → Epic-first filing and Docket approval parts before filing.
   Use `$TICKETS new "<mistake> -> <fix>" --type chore --labels lesson --body "$proposal"`, with `--parent` when filing under an epic, then `$TICKETS check`. Under `## How to check`, describe how to verify the fix and whether it was made or filed.

Done when the lesson ticket exists and you have told the user, in one line, the fix and the ticket ID.

For a repo-wide sweep of repeated mistakes, the user runs `correct`.
