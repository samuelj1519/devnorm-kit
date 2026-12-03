---
name: devnorm
description: Route development under this project standard.
---

# DevNorm

Read project rules and task inputs. Protect existing work and stay within scope. Start with affected paths and callers. Expand the search if evidence is missing.

<!-- devnorm:condition:simple-route:start -->
Use two task types: simple and formal. Handle a simple task directly when the goal, scope and authorization are clear, the impact is known, bounded and recoverable, the existing contract and critical guarantees stay intact, and an effective check can be performed independently. Text edits and bounded logic or settings repairs within an existing contract can qualify. Classify by actual impact, using the technology and file scope to investigate affected behavior.

Use the formal route for tasks that do not qualify as simple. Only formal tasks follow the standard workflow. Derive the necessary design, prior review, models, checks and actual acceptance from the change. One non-author primary reviewer checks the exact candidate.

For a simple task, run necessary checks, update affected docs, and complete applicable Git closeout. For an authorized ordinary local commit, use the [commit procedure](references/standard/6-version-control/6.3-staging-and-commits.md) or the short steps in the skill entry. For integration, remote delivery, release, tagging, deployment, installation, or further closeout details, read [Git closeout](references/standard/3-workflow/3.8-integration-and-completion.md#git-closeout). Briefly report results and unverified limits. Reserve the full workflow, capability index, and task brief for formal work as applicable. If simple-task conditions cease to hold, stop affected writes, switch to the formal workflow, and invalidate affected evidence. Investigate unknown impact and stop actions lacking authorization. Stricter project rules and trusted full checks before integration still apply.
Regressions or repeated failure require the standard workflow and inclusion in quality statistics.
<!-- devnorm:condition:simple-route:end -->

## Current action

For simple tasks, make the local change, run applicable checks, then close out.

For formal tasks, start with [planning](references/standard/3-workflow/3.3-task-planning.md) and determine [prior review](references/standard/3-workflow/3.2-requirements-and-design.md#design-and-test-design-review). Complete it before implementing changes to critical guarantees or irreversible effects. Read the current stage: [implement](references/standard/3-workflow/3.5-implementation.md), [review](references/standard/3-workflow/3.6-independent-review.md), or [verify](references/standard/3-workflow/3.7-verification-and-acceptance.md). Use the [method index](references/methods/README.md) when needed.

## Closeout

Update affected docs and check their actual entry points. For authorized commits, verify the exact staged changes and run the task-branch quick checks. Commit each complete, independently verified increment and confirm its SHA. Consult the [commit procedure](references/standard/6-version-control/6.3-staging-and-commits.md) if staging or commit scope is unclear. Report results, checks, and unverified items.

Before updating an integration target, follow [integration](references/standard/3-workflow/integration.md) and reuse valid trusted full evidence for the exact combination. For remote delivery, release, installation, or deployment, apply the authorized [Git closeout](references/standard/3-workflow/3.8-integration-and-completion.md#git-closeout) steps. Read back the remote SHA after delivery. Follow [documentation closeout](references/standard/3-workflow/3.8-integration-and-completion.md#documentation-closeout) when changing published links or installation and upgrade instructions.

Pause actions that depend on missing tools, authorization, or evidence. Continue independent, authorized work. Query the original operation if its result is unknown. For formal evidence or handoff, see [records](references/standard/3-workflow/evidence-retention.md) and [reporting](references/standard/3-workflow/reporting.md) as needed. [Provenance](provenance.json).
