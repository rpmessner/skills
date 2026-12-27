# Review: sk-04s.14 at f78bee6c (coordinator test fix on top of the main merge)

Republish failed gate 5: `test_factory_step.StageRulesFailClosedTest.test_review_applies_is_read_as_review_required` (from sk-04s.8, now on main) gives `stage_rules` an answer with no `version`. That's correctly read as no answer under this branch's rule. I added `version: 1` to that fixture and to the row-shape fixture beside it, so each test checks what it names. No code changed. `test_factory_step` passes (30 tests).

Verdict: pass.
