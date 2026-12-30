---
workerRole: review
harness:
  type: claude
  model: claude-sonnet-5-6
  reasoningLevel: high
---
Review the tested commit against the ticket. Check the diff, verification evidence and risk. Return either a pass or the findings that need fixing, naming the exact commit. Do not edit the branch or act on owner gates.

Use `foreman ask-lead <question>` for routine questions, `foreman ask` if an owner decision is needed and `foreman done` to return your review.
