# Bounded Dispatch & Metric Optimization

- Keep diagnostic metrics (100% coverage, tight line/complexity limits, mutation scores, private docs) as reports, NEVER daily hard gates.
- Before retries or metric-driven fixes, run `dn budget reserve --task <id> --cause <c> --op <op>`:
  - Duplicate `(task, cause)` triggers 0 extra calls; top-ups ≠ authority; unknown/0 balance pauses billable work.
- If a proxy metric diverges from user outcomes, pause optimization while keeping hard gates intact.
- Second occurrence of a finding class requires automation or documented manual review (`HealthInv`); new default gates must pass 4 checks: real bugs, not native, offline/parallel-safe, worth noise.
