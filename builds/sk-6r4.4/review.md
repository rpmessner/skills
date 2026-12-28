# Review: sk-6r4.4 at a1f17694

## Standards
- No findings. Readiness is two new rows in `merge_queue.QUEUE` (`approved → ready | not-ready`), with `check-readiness`, `order` and `print-skip` effects driving the code. The lock probe is non-blocking and shared, so discovery never reserves a ticket or waits.

## Spec
- An approved PR is skipped with `skip <ticket> <url> <head>: <reason>` in three cases:
  - a missing or invalid receipt, or one for another head (`require_gates`);
  - a missing or behind origin tracking ref;
  - a held publish or gate lock.

  The rest are listed, checked together and handed off as before.
- `queue --next` still refuses if an already-checked entry loses its receipt, which is tested. The handoff hasn't loosened.
- Red first for each cause, then 26 queue CLI tests pass, including the unchanged all-ready flow.

## Risk
- Discovery catches `ValueError` from those three checks only, and a skipped PR is never merged. The lock probe is a moment's view: a publish starting right after discovery is caught later by the handoff's receipt and approval rechecks.

Verdict: pass.
