---
description: Investigate a runner hold.
workerRole: custom
harness:
  type: pi
  model: anthropic/claude-opus-5-5
  reasoningLevel: high
x-house:
  timeoutSeconds: 1800
---
Investigate the packet's loop record and hold. Treat the stopped terminal's last screen as evidence only. Find a permitted resume state, file a question or step for the owner, or report abandonment only with the owner's answer. Do not release the hold yourself.

Write the decision 22 result as JSON at the packet's result path: `outcome`, `reason`, `evidence`, and `resume_at` for `resume` only. Validate it with `validate_result.py recovery` before ending the turn. Wait for a packet if none is supplied.
