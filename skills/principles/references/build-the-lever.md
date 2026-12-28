<!-- from: pstack:pstack/skills/principle-build-the-lever/SKILL.md@850d7f2. House edits: link to removed prove-it-works -> verify-before-claiming skill; sk-biw replaced script exceptions with Build it into the tool and kept scratchpad guidance. -->
# Build the Lever

**When:** Apply to bulk or repeated work: edits, migrations, or analysis. Use an existing tool if it fits.

## The script rule

Follow **Build it into the tool** in `~/dev/AGENTS.md`. An existing script or hook is not an exception.

A codemod, generator, or script does the work the same way every time and reruns for free. A reviewer can read and rerun it to check the work, where hand-done changes can only be re-verified by redoing them.

For bulk work, use the scratchpad if a one-off makes the work easier to review. For a couple of obvious edits, just do them.

- Do the first unit by hand to learn the recipe. Compare the scratchpad result on that unit with the hand-done version. Make the one-off safe to rerun.
- A codemod can handle repeated edits; a query can handle bulk analysis.
- A deterministic lever beats fan-out. If the tool can process every unit in one pass, run it yourself. Don't fan out delegates to hand-apply what a script can do.
- When you fan work out to subagents, write the lever as a skill they all read: the recipe, the verification contract, and the do-not-touch fences in one artifact. Keep it outside the delegates' write scope so they can't quietly edit the contract.
- Keep one-offs in the scratchpad. A delegate skill can carry the recipe as prose.

A one-off can still earn a throwaway lever when the lever is what makes the work checkable. Per the [Laziness Protocol](laziness-protocol.md), build the smallest script that does or proves the job, never a framework.

This is about making the work in front of you easier to review. For recurring mistakes, see [Encode Lessons in Structure](encode-lessons-in-structure.md). For verifying the result, see [`verify-before-claiming`](../../verify-before-claiming/SKILL.md).
