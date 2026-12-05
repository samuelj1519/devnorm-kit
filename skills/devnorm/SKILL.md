---
name: devnorm
description: Route development under this project standard.
---

# DevNorm

Read project rules and task inputs. Protect existing work and stay within scope. Start with affected paths and callers. Expand the search if evidence is missing.

<!-- devnorm:condition:simple-route:start -->
Use two task types: simple and formal. Handle a simple task directly when the goal, scope and authorization are clear, the impact is known, bounded and recoverable, the existing contract and critical guarantees stay intact, and an effective check can be performed independently. Text edits and bounded logic or settings repairs within an existing contract can qualify. Classify by actual impact, using the technology and file scope to investigate affected behavior.

Use the formal route for tasks that do not qualify as simple. Only formal tasks follow the standard workflow. Derive the necessary design, prior review, models, checks and actual acceptance from the change. One non-author primary reviewer checks the exact candidate.

For simple tasks, run the necessary checks, update affected documentation, and report results and limits. Follow the [commit procedure](references/standard/6-version-control/6.3-staging-and-commits.md) for an authorized local commit. For integration, remote delivery, release, installation or deployment, follow [Git closeout](references/standard/3-workflow/3.8-integration-and-completion.md#git-closeout). If impact exceeds the original scope, pause affected writes, investigate, reclassify and update the evidence.
Classify failures by cause. Escalate to the formal route and quality statistics for a confirmed regression or repeated failure of the same behavior after substantive repair. Environment failures consume budget and leave required checks pending. For a planned negative test, confirm that the intended assertion failed.
<!-- devnorm:condition:simple-route:end -->

## Formal tasks

Set [critical behaviors and criteria](references/standard/3-workflow/3.2-requirements-and-design.md#design-and-test-design-review) in the existing [task record](references/standard/3-workflow/3.3-task-planning.md). Obtain prior non-author review for material changes to core journeys, commitments or critical guarantees, or for irreversible effects. Open the current stage: [implement](references/standard/3-workflow/3.5-implementation.md), [review](references/standard/3-workflow/3.6-independent-review.md) or [accept](references/standard/3-workflow/3.7-verification-and-acceptance.md). Consult [methods](references/methods/README.md) as needed.

## Closeout

Check affected docs at their actual entry points. Verify changed install or upgrade commands and published links under [documentation closeout](references/standard/3-workflow/3.8-integration-and-completion.md#documentation-closeout). For authorized commits, quick-check the exact staged changes, promptly commit each complete, independently verified increment and confirm its SHA. Before [integration](references/standard/3-workflow/integration.md), confirm trusted full results for the exact combination. Check authorization under [Git closeout](references/standard/3-workflow/3.8-integration-and-completion.md#git-closeout) and read back the remote SHA after pushing.

Missing tools, authority or evidence hold dependent actions. Continue independent authorized work. Query the original operation if its outcome is unknown. Report results and gaps using [evidence](references/standard/3-workflow/evidence-retention.md) and [handoff guidance](references/standard/3-workflow/reporting.md) as needed. [Provenance](provenance.json).
