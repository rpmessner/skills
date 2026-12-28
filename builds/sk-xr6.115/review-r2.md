# Review: sk-xr6.115 at 16589f4f (coordinator merge of main c584dd9c)

Sent back for a conflict with main (PR 416 at 528497a). The one conflict was in `test_closeout.py` `test_running_publish_is_not_unreported`. sk-xr6.117 (now on main) stopped popping `HC_TERMINAL_ID`, so the gate run keeps prepare's foreman and records its start. This branch added `GO_STATE_TMP_WARN_FRACTION='2'`. The merged test keeps main's comment and no pop, and adds this branch's env. That test and the related tests (`-k unreported -k go_state`) pass. No code changed.

Verdict: pass.
