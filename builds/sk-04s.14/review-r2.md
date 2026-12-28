# Review: sk-04s.14 at 20f9c0b7 (coordinator merge of main d19d9d92)

Sent back for a conflict with main (PR 411 at be25d53). The one conflict was in `test_closeout.py`: this branch added `test_unknown_rules_version_keeps_review_even_when_its_answer_says_never` next to a test that sk-04s.8 (now on main) replaced with `visible_publish_fixture` and new visible-skip tests. I kept the new test and main's replacement. Nothing else changed. The related tests pass (`-k rules_version -k visible`, 5 tests).

Verdict: pass.
