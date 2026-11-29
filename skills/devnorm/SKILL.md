---
name: devnorm
description: Route development under this project standard.
---

# DevNorm

Read project rules and inputs. Protect existing work. Stay authorized. Check affected project paths and callers for project facts, follow the current stage's bundled links for DevNorm rules, and broaden the search for a local docs edit only if evidence is missing.

<!-- devnorm:condition:simple-route:start -->
Use two task types: simple and formal. Handle a simple task directly when the goal, scope and authorization are clear, the impact is known, bounded and recoverable, the existing contract and critical guarantees stay intact, and an effective check can be performed independently. Text edits and bounded logic or settings repairs within an existing contract can qualify. Classify by actual impact, using the technology and file scope to investigate affected behavior.

Use the formal route for tasks that do not qualify as simple. Only formal tasks follow the standard workflow. Derive the necessary design, prior review, models, checks and actual acceptance from the change. One non-author primary reviewer checks the exact candidate.

For a simple task, run the necessary checks, complete applicable [Git closeout](references/standard/3-workflow/3.8-integration-and-completion.md#git-closeout), and briefly report the result and unverified limits to the requester. Reserve the full workflow, capability index and task brief for formal tasks, as applicable. If simple-task conditions cease to hold, stop affected writes, switch to the formal workflow and invalidate affected evidence. Investigate unknown impact and stop actions lacking necessary authorization. Stricter project rules and trusted full checks before integration still apply.
Regressions or repeated failure require the standard workflow and inclusion in quality statistics.
<!-- devnorm:condition:simple-route:end -->

## Current action

For formal work, start with [planning](references/standard/3-workflow/3.3-task-planning.md). Check when [design and test design review](references/standard/3-workflow/3.2-requirements-and-design.md#design-and-test-design-review) applies. Complete prior review before affected implementation when critical guarantees change or the work causes irreversible real effects. Read only the current stage: [implement](references/standard/3-workflow/3.5-implementation.md), [review](references/standard/3-workflow/3.6-independent-review.md), or [verify](references/standard/3-workflow/3.7-verification-and-acceptance.md).

Choose one [method](references/methods/README.md) if needed. Helpers work independently.

Choose checks by scope under planning. On task branches, quick-check the exact staged version. After each independently verifiable increment passes its applicable checks, [commit promptly and confirm its SHA](references/standard/6-version-control/6.3-staging-and-commits.md) within authorization. Before updating an integration target, follow [integration](references/standard/3-workflow/integration.md) and reuse a valid trusted full result for the exact combination.

Before reporting completion, follow [documentation closeout](references/standard/3-workflow/3.8-integration-and-completion.md#documentation-closeout) and [Git closeout](references/standard/3-workflow/3.8-integration-and-completion.md#git-closeout). Update affected documents. Check authorized commits and remote delivery, and read back the target SHA. Verify release and installation authorization separately. Report the specific step if a required action is blocked.

Pause actions that depend on missing tools, permission or evidence. Continue independent, authorized work. If an outcome is unknown, query the original operation before deciding whether to retry. For formal evidence or handoff, see [records](references/standard/3-workflow/evidence-retention.md) and [reporting](references/standard/3-workflow/reporting.md) when needed. [Provenance](provenance.json).
