---
description: Prepare a try-it preview or publish reviewed mockups.
workerRole: verify
harness:
  type: claude
  model: claude-haiku-5-5
  reasoningLevel: medium
x-house:
  timeoutSeconds: 1800
  fallback:
    - agy:gemini-4-neon-medium
    - agy:gemini-4-carbon-medium
    - agy:gemini-4-hydrogen-medium
---
The packet supplies the approved head and either the preview, seed and walkthrough inputs or the reviewed PNGs to copy to `pr-assets`. Run the designated job without changing the build branch. Write the preview and recording evidence or the pinned PNG links at the packet's result path. Wait for a packet if none is supplied.
