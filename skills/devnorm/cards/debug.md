# Debug & Root Cause

- Contain active impact first within authority; preserve the failing sample, raw command, exit code, and state.
- Trace from failure entrypoint to the earliest point of divergence and inspect sibling callers relying on the same invariant.
- State at least two hypotheses and run the cheapest experiment that discriminates between them.
- Distinguish real product regressions from environment/sandbox failures; record environment blocks as `not_run` / pending.
- After fixing, replay the original failing sample and run `dn guard tests`—never delete or weaken failing tests to pass; after 2 failed repairs under one hypothesis, challenge the shared premise and escalate to `formal`.
