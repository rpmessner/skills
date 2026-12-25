# sk-gmv.1 report

## What changed (commit 51d444fc on docs/sk-gmv.1-script-rule)
The rule is stated once, in `skills/principles/references/build-the-lever.md` under "The script rule": agents write prose by default, and a new committed script, or a new check inside one, needs one of four reasons (irreversible action, state shared between agents, strict validation, heavy parsing). It says to state the reason in the commit or ticket. It names what is outside the rule: scratchpad scripts, tests, hooks, existing scripts. It also says a short command sequence is prose.

Pointers and wording changes, each now agreeing with the rule:
- `build-the-lever.md`: "Default to building the lever" and "Applying this principle produces a file" are gone. The lever is a throwaway unless the rule admits a committed script. A delegate skill (prose) is always allowed.
- `encode-lessons-in-structure.md`: the "Pick the strongest mechanism" text now says "among those the script rule admits". Pattern step 1 points to the rule.
- `principles/SKILL.md`: the two index lines are updated. The `description:` is unchanged.
- `lessons/SKILL.md` step 3: it now says "check or prose". A repeat needs a check. A first incident may take prose. A new script or script check must pass the rule. The "too much work" line now applies to repeats only, where the check gets filed as a ticket.
- `writing-for-agents/references/skill-mechanics.md`: a bundled script needs a reason from the rule.

`catalog.toml` and all scripts, hooks and tests are untouched.

## Evidence
- `python3 scripts/check.py`: 68 skills, always-on ~4109/4200 tokens, 0 errors. No description changed.
- Gate recorded: `python3 scripts/check.py`, passing at HEAD 51d444fc (`closeout.py gate sk-gmv.1 --gate 'python3 scripts/check.py'` returned "gates docs/sk-gmv.1-script-rule: ok").

## Three-case trial
Three fresh Claude Code Haiku sessions ran in a scratch directory with `hc run --bg`, labelled `scratch=1` and `ticket=sk-gmv.1`. Each was given only four changed files (build-the-lever, encode-lessons-in-structure, lessons, principles index) plus the case. Each session first showed a "Trust this folder?" prompt for the scratch dir. I accepted it in my own children. The scratch dir holds only copies of the docs. All three sessions were stopped with `hc kill`. Addresses: t7z1, t7z2, t7z3.

1. Pinned merge approval, expected script. t7z1 answered verbatim: "script. Reason: irreversible action, because a merge cannot be undone, which is one of the four reasons in the script rule (build-the-lever). Prose already failed here, and lessons says a repeat needs a check, not more text. The guard should block gh pr merge unless the exact pinned head SHA has Ryan's approval."
2. Style correction (em dashes), expected prose. t7z2 answered verbatim: "prose. No script-rule reason fits: an em-dash rule is a style preference, not an irreversible action, shared state, a format gate, or heavy parsing. The build-the-lever file says "it is repeated" is not a reason, and lessons allows prose for a first incident. Put the rule in the repo's AGENTS.md or the PR-writing skill."
3. Short git sequence, expected prose. t7z3 answered verbatim: "Prose. Under the script rule in build-the-lever, "a short sequence of commands is prose," and none of the four reasons fit: the refresh is not irreversible, no state is shared between agents, nothing needs strict validation, and nothing needs heavy parsing. "It is repeated" is explicitly not a reason, so the fix is the three-command sequence written into the skill or AGENTS.md that applies."

All three matched. The cases were my own paraphrases of the brief's, so the trial is a sanity check, not a blind test.

## Review notes
- Standards (`writing-for-agents`): the rule appears once and every other place points to it. Descriptions are unchanged and no workflow summary was added.
- Spec: all Touches lines are covered. Unverified: the trial sessions did not see the `skill-mechanics.md` edit.
- Risk: the `lessons` step 3 edit changes when prose is accepted. A repeat still forces a check, so the earlier "prose failed once, so check" behaviour holds. Open: a first incident can now end in prose without a check, which is the intended trade-off.
- Open question: `lessons` step 3's check kinds (hooks, tests) sit outside the rule, so a hook is still a legal way to encode a lesson. This matches "Out of the rule: hooks".

## Remaining work
None.
