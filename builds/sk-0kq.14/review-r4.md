# Review: sk-0kq.14 at dbcbed8f (coordinator merge of main 97cb0fd6)

Sent back for a conflict with main (PR 414 at 054ca20). The only conflict was the first paragraph of `skills/dispatch/models.md`. sk-04s.15 (on main) added a Docket **Model defaults** paragraph before it and reworded three sentences of it. This branch rewrote the fallback sentence and the builder-default sentence of the same paragraph.

The resolution keeps main's new paragraph and this branch's paragraph, with main's three rewordings applied to it: "The legacy builder model, factory fallback list, …", "Omit `--model` to use the applicable defaults and fallback rules.", and "the factory builder default is Pi `openai-codex/gpt-6.2-sol`". This branch's sentence listing the factory fallback order, now with `codex:gpt-6.2-sol` first, replaces main's "Codex entries are not in the factory fallback list".

The code merged on its own: docket's defaults come first, then the factory builder and fallback list this branch changes. `check_factory.py` reports 0 errors. `test_model_fallback` passes, and so do `test_launch -k model -k fallback -k default`.

Verdict: pass.
