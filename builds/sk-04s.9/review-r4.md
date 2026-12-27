# Review: sk-04s.9 at 958d7da6 (coordinator merge of main 4a4cd649)

Republish conflicted with sk-04s.10 and sk-04s.11, which merged after the round-3 merge:
- `closeout.py`: this branch's `TRY_IT_REQUIRED` and sk-04s.11's `TRY_IT_STALE`;
- `launch.py`: this branch's `design_skip` and `unpicked_visible`, and sk-04s.10's `review_applies_at_pull`.

Each side added its own definitions, and I kept them all unchanged.

Interaction checked: sk-04s.11's stale try-it error fires only when the current stage is try-it with a recorded head, which means try-it ran. A try-it skipped by settings never reaches that stage. The related closeout tests pass (`-k visible -k try_it -k TrialCarry -k risky`).

Verdict: pass.
