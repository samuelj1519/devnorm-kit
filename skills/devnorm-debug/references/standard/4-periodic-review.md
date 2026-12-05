# 4. Periodic review

Use actual delivery outcomes to improve the product and process. Track findings in the original task or incident record. Address behaviors needing repair under the [workflow](3-development-workflow.md).

## 4.1 Scheduled checks

Run registered gates and required project checks under [milestone checks](1-principles.md#18-milestone-checks). Mandatory automated checks remain pending until run. Choose architecture checks by consequence. If a commitment breaks, which user or caller is affected? For each distinct risk, show that a valid case passes and a violating case fails for the expected reason. Reuse evidence that verifies several constraints. Add a check for an unprotected consequence. Keep its purpose, baseline, interval and owner in the existing checklist.

Examine a delivered task. Could the user complete it? Who picked up the rework? If actual use has yet to occur, name the observation point and owner. Use rework and review findings when they inform a decision about a specific problem. Never use counts of findings or checks to score contributors. Judge the observed benefit, cost and affected people against the approved trade-off. Continue a trial within scope when commitments hold. Pause expansion and consult the owner for excess cost, a broken commitment or an unsettled trade-off. Measure production cost only with authorized data. Compare unit costs over comparable periods and workloads. Mark incomplete billing data unknown. Apply the [release stop conditions](3-workflow/3.7-verification-and-acceptance.md#verification-and-recovery-after-production-deployment) at release.

For each anomaly, identify an affected behavior or missing observation. Investigate a mutation survival threshold under section 1.8. Escalate a regression demonstrated against a working version under [task classification](3-workflow/3.1-task-classification.md). Repair other confirmed low-risk defects directly and replay the failure. For missing evidence, conflicting rules or exhausted capacity, retain the result and owner and hold dependent actions. Track a mandatory gate separately from any further testing. Route automatic work under the [execution contract](2-project-setup.md#23-tooling-and-environment).

## 4.2 Prevention and automated checks

Group events by business operation and independently observed effect. Duplicate notifications about one order count once. A different order with its own original failure is a separate event. On the second occurrence of the same mechanism, the coordinator checks for a prevention task or a reason automation is unavailable. Reuse the known cause. Any new dispatch still needs evidence, authority and budget.

Prefer fixing structure, types or an [automated check](1-principles.md#151-selecting-checks) where the failure occurred. Require the original fault to fail and valid behavior to pass. Distinguish filing a task, enabling a check and catching the original error at the real entry. For performance or cost regressions, verify the cause, then check related paths. Refer out-of-scope work to its owner. New project gates require independent review. Use [limits and exceptions](1-principles.md#152-limits-and-exceptions) for a reduction in protection.

## 4.3 Long-term requirements and temporary measures

Retain approval for critical commitments, applicable prior review, independent review, actual verification, architecture constraints and test protection. For duplicated steps, ask which release, stop or recovery decision they last changed. When a trusted entry gives equivalent results, trial removing duplicate work within authority, then verify the original failure and valid path.

Replace temporary input locks, readiness, approval or notification adapters after equivalent native behavior covers the existing entries, live checks meet pre-agreed criteria at representative entries and through relevant handoffs or recovery throughout the observation period, and the requirements owner approves. For interruption, restart or unknown outcomes, verify original-operation lookup, prevention of duplicate effects and recovery. Stop a trial and restore protection if the original safeguard fails.

## 4.4 Improving and maintaining the standard

Start a bounded trial from observed friction or waste. Specify the decision that could change, minimum worthwhile benefit, quality to preserve, scope, deadline and stop conditions. Record the result in the existing [lessons record](../../assets/templates/lessons.md). End the review when there is no decision to change.

For example, compare consecutive, similar reversible tasks over two weeks. Pair tasks by type and alternate current and proposed practices with the same tools, authority and criteria. Blind the reviewer to candidates where useful. Retain failures and retries. Replay a prior fault unseen during development to check for false admission. Compare maintainer minutes spent working, reading, reviewing and remedying failures; elapsed delivery time; actual model usage or cost; later rework; and the user's next actual task outcome. Account for overlapping tools in elapsed time. Exclude unattended waiting from hands-on time and mark missing measurements unknown.

Report each outcome when samples are sparse. Adjust or end a trial that misses its agreed benefit. Pause the affected automation after a false admission with unauthorized effects, irreversible writes or another project-defined severe consequence. To retain, simplify or remove a rule, verify the original risk remains controlled. Promotion into the common standard also requires independent evidence from at least two projects with their own callers or operating conditions (duplicating one fixture is insufficient), a scoped trial, independent review and requirements-owner approval. Record the exact release, scope, activation and withdrawal instructions. Each project opts into its version.
