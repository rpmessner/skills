# Review: sk-04s.12 at 3c269209 (coordinator merge of main 71500a8b)

Sent back for a conflict with main (PR 410 at 06d8b0b). The one conflict was the `rules()` test helper's signature in `test_closeout.py`. This branch added `install=None`, and sk-04s.9 (now on main) added `try_it=(...)`. The merged body already uses both, and every call passes `install` by keyword. The signature now takes both, with both comments. No code changed. The related tests pass (`-k install -k settings -k visible`).

Verdict: pass.
