# Review: sk-xr6.102 at c75269e (coordinator self build)

## Standards
- One bullet in `chat.md`, next to the other owner-ask lines, using the same full `ask.py` path as line 7. `docket question new --help` confirms `--kind confirm` and `--evidence`.

## Spec
- A plan waiting for the owner's yes is a confirm card with the plan file as evidence, never a chat question. The sidebar only shows the plan. The rule wins over the harness's reply-and-wait note.
- **Trial:** a fresh `claude -p` Haiku session was given the rule, the prompt.submit note and a plan request. It answered: "I file a confirm card with `ask.py question fe-zrt --kind confirm …`, passing the plan file as `--evidence`… The owner's yes comes back through that card, not in chat."

## Risk
- Docs only.

Result: pass.
