## Summary

Agents now write prose by default. A new committed script, or a new check inside one, needs one of four reasons: an irreversible action, state shared between agents, strict validation, or heavy parsing. On 2026-12-24 you asked whether our script-heavy practice was justified. Dispatch's non-test code had grown from 1,642 lines on 2026-12-14 to 13,169 lines, and our rules pushed toward scripts with nothing pushing back. You chose "File both" (sk-q-37b8a9b1ced9559a). This is the rule; sk-gmv.2 audits the existing scripts.

```diff
 principles/references/build-the-lever.md
-  Default to building the lever. Applying this principle produces a file.
+  ## The script rule: prose by default; a committed script needs one of four reasons
+  not reasons: "more reliable", "it is repeated"; out of the rule: scratchpad, tests, hooks, existing scripts
 principles/references/encode-lessons-in-structure.md
-  Pick the strongest mechanism
+  ... among those the script rule admits
 lessons step 3
-  a check is the default; prose only with "check rejected"
+  a repeat needs a check; a first incident may take prose; a new script check must pass the rule
 principles/SKILL.md index lines, writing-for-agents skill-mechanics: point to the rule
```

Tickets: sk-gmv.1

## Evidence

- **Three fresh Claude Code Haiku sessions,** given only the changed files:
  - pinned merge approval → "script. Reason: irreversible action…";
  - an em-dash style correction → "prose. No script-rule reason fits…";
  - a short git sequence → "Prose… 'a short sequence of commands is prose'".
- The cases were paraphrased, so the trial is a sanity check, not a blind test.
- **Gate:** `python3 scripts/check.py` passes. No description changed; always-on is ~4109/4200 tokens.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- How agents choose between a script and prose, through `principles` and `lessons`.
- Existing scripts, hooks and tests are untouched.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
