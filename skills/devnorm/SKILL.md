---
name: devnorm
description: Choose how to investigate, implement, verify or deliver a user's task.
---

# DevNorm

Read the project rules and request. Start with existing evidence. Contain incidents within authority. Query the original operation if its effect is unknown.

<!-- devnorm:condition:simple-route:start -->
Identify the task, expected improvement and authorized effects. Route changes that require prior review under §3.2 to formal work first. A material change to a core user journey needs prior review even if reversible and compatible with the existing contract. For other changes, act directly if the goal, scope and authority are clear, the impact is known, bounded and recoverable, existing contracts and guarantees hold, and an effective independent check is possible. Verify the outcome, update affected docs and report gaps in the original request. A simple observation or one-off service can close once its outcome is checked. A formal single-use artifact still needs review. External effects require separate authority.

For other work, choose design, prior review, models and acceptance by impact. A candidate for delivery gets a non-author primary review. Hold out-of-scope writes, investigate and reclassify. Escalate confirmed regressions or repeated failures after substantive repair to formal work and quality statistics. Environment failures consume budget and leave required checks pending. A planned failure must hit its intended assertion.
<!-- devnorm:condition:simple-route:end -->

Open only what can change the next decision. For an unclear need, consequential choice or prior-review decision, use [design and prior review](references/standard/3-workflow/3.2-requirements-and-design.md#design-and-test-design-review). As needed, [plan work](references/standard/3-workflow/3.3-task-planning.md), [implement](references/standard/3-workflow/3.5-implementation.md), [review](references/standard/3-workflow/3.6-independent-review.md) or [accept](references/standard/3-workflow/3.7-verification-and-acceptance.md).

Judge metric gains against the approved benefit, costs and affected people. Pause optimization for an exceeded limit or broken commitment. Close an explained gap with no missing behavior; pause an unresolved investigation at its limit. A failing gate still holds its action. Further work needs a concrete gap or bounded authority. Before [automatic dispatch](references/standard/2-project-setup.md#23-tooling-and-environment), check the basis, permission and balance.

When authorized, [quick-check staged changes](references/standard/6-version-control/6.3-staging-and-commits.md), promptly commit the verified increment and confirm its SHA. [Integration](references/standard/3-workflow/integration.md) needs trusted full results for the exact combination. [Push, release, installation and deployment](references/standard/3-workflow/3.8-integration-and-completion.md#git-closeout) need separate authority. Read back pushes. Verify changed commands or links [at their entries](references/standard/3-workflow/3.8-integration-and-completion.md#documentation-closeout). Hand off verified outcomes, gaps and [original evidence](references/standard/3-workflow/evidence-retention.md). [Provenance](provenance.json).
