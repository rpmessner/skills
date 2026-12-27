# Review r2: sk-04s.5 at 0ee24c04

## Spec
- **Important, regression for builds launched before this change.** `require_custom_steps` refuses publish and install whenever loop.md has `Rule copy: saved|existing` and `custom-steps.json` is missing. 15 loop records in this checkout already have a saved rule copy and no steps file, because they launched before sk-04s.5 existed. That includes every live build: sk-04s.7, .8, .9, .10, .11, .12 and sk-xr6.114. After this merges, each of their publishes would be refused. Fix: launch always records what it did, `- Custom steps: saved N` or `- Custom steps: unreadable (...)`. Refuse only when that line says unreadable, or says saved while the file is missing or unreadable. A loop with a saved rule copy and no `Custom steps:` line launched before this feature and runs no steps, as before (no project follows settings yet, so it can't have steps). TDD: one test for a pre-feature loop (saved copy, no line, no file) → publish goes on.

## Standards, Risk
- Otherwise the refusal text and placement are good: before push at publish, and before install.

Verdict: send back.
