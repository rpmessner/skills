<!-- from: pstack:pstack/skills/principle-build-the-lever/SKILL.md@850d7f2. House edits: link to removed prove-it-works -> verify-before-claiming skill. -->
# Build the Lever

**When:** Apply to bulk or repeated work: edits, migrations, analyses, checks. Decide whether the tool is a committed script (the rule below), a throwaway, or prose a skill carries.

## The script rule

Agents write prose by default. Commit a new script, or a new check inside an existing one, only for one of four reasons:

1. **Irreversible action**: it deletes, publishes, merges or spends, and a wrong run cannot be undone.
2. **State shared between agents**: more than one agent reads or writes the same file, ticket or record, and a script is the one writer.
3. **Strict validation**: a yes/no answer that must not depend on an agent's reading, such as a manifest or format gate.
4. **Heavy parsing**: structured input too large or too fiddly to read by hand, such as logs, diffs or a data dump.

State the reason in the commit or ticket. If none fits, write the instruction as prose in the skill or `AGENTS.md` that applies; "it would be more reliable" and "it is repeated" are not reasons. A short sequence of commands is prose.

Out of the rule: throwaway scripts in a scratchpad, tests, hooks, and scripts that already exist. Other places point here; they do not restate it.

A codemod, generator, or script does the work the same way every time and reruns for free. A reviewer can read and rerun it to check the work, where hand-done changes can only be re-verified by redoing them.

Build the lever when the work is bulk and the tool is throwaway, or when the script rule above admits a committed one. For a couple of obvious edits, just do them.

- Do the first unit by hand to learn the recipe, then build the tool. Prove it by rerunning it on that unit and diffing against your hand-done version. Make the lever safe to rerun.
- Codemod or script for edits, generator for repetitive files, a dump-to-sqlite query for analysis, a rerunnable check for verification.
- A deterministic lever beats fan-out. If the tool can process every unit in one pass, run it yourself. Don't fan out delegates to hand-apply what a script can do.
- When you fan work out to subagents, write the lever as a skill they all read: the recipe, the verification contract, and the do-not-touch fences in one artifact. Keep it outside the delegates' write scope so they can't quietly edit the contract.
- Keep the lever in the scratchpad unless the script rule admits it. A delegate skill (prose) is always allowed.

A one-off can still earn a throwaway lever when the lever is what makes the work checkable. Per the [Laziness Protocol](laziness-protocol.md), build the smallest script that does or proves the job, never a framework.

Distinct from [Encode Lessons in Structure](encode-lessons-in-structure.md), which makes a recurring instruction a durable guardrail. This is throughput and reviewability on the work in front of you. For scripting the verification itself, see the [`verify-before-claiming`](../../verify-before-claiming/SKILL.md) skill.
