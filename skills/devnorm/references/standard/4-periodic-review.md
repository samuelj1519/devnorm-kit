# 4. Periodic review

Review accumulated issues each cycle. Follow the [development workflow](3-development-workflow.md) for repairs.

## 4.1 Scheduled checks

The assigned owner checks dependencies, test strength, duplication, complexity, documentation and quality data under [milestone checks](1-principles.md#18-milestone-checks). Register one checklist, including 3–5 architecture health checks, the schedule, baselines and owners in the project execution contract. Use the [periodic review method](../methods/periodic-review/METHOD.md) as needed. Keep unrun checks pending. Required automated checks must actually run.

If the mutation survival rate exceeds the threshold set at adoption, follow section 1.8.

Use existing task records and raw logs to summarize rework, review findings and regressions. Investigate waiting or rework using the backlog, duplicate checks, false positives and handoff costs where useful. Mark missing data unknown.

For production cost or performance monitoring, use authorized read-only access to billing, workload counts and versions. Compare equivalent periods per unit of work, such as reads, writes or cost per thousand successful requests. Break down by tenant or traffic type as needed to distinguish changes in volume, traffic mix or consumption per unit. Keep incomplete bills pending and use the required runtime and business signals for the release decision. See [post-deployment verification](3-workflow/3.7-verification-and-acceptance.md#verification-and-recovery-after-production-deployment).

Repair and recheck low-risk findings directly. Follow section 3.8 when merging. For rules, protection, dependencies, architecture or recurring systemic problems, revisit requirements, dependencies, costs and risks in the task brief. Check the completed scope, version and evidence after repair and replay the original failure.

For unresolved blockers, preserve evidence and ownership and report the blocked action at the stop condition. Give other improvements an owner and follow-up date. Opening a task, abandoning the work or delivering part of it cannot close the original defect as repaired.

Preserve failures and notify the coordinator when a tool or owner is missing, decisions conflict or waiting expires. Apply section 2.2 and existing authorization to changes in approved architecture decisions, dependencies, permissions, protection or limits. If reduced checking causes a regression, keep the failure and propose restoring or strengthening checks.

## 4.2 Prevention and automated checks

On first confirmation, record the source, failure mechanism, count and owner. Include systemic problems found during direct work. Merge evidence from repeated reports or reviews of the same incident and count it once. Count a recurrence when the same mechanism causes a separate incident. Preserve evidence while the cause remains unknown.

For reproducible defects, prefer prevention through types, structure or [automated checks](1-principles.md#151-selecting-checks) within current authorization and reasonable cost. Register an automation task in the original record when machine checks are feasible. If prevention is out of scope or unsuitable now, record the reason and next step. If automation is infeasible, record the specific reason, manual check and review date.

By the second confirmed incident of the same class, a prevention task or specific reason automation is infeasible must exist. The coordinator fills any gap before the task ends. Independently review new project-wide gates under the formal workflow. Classify a local regression assertion under [task classification](3-workflow/3.1-task-classification.md).

Check every protection against the original fault and repaired or normal behavior. Record defect confirmation, task registration, check activation and observed prevention separately. For performance or cost regressions, reproduce the issue or verify its cause, then check other paths affected by the same mechanism. If the defect recurs, repair the existing check and record the regression. Apply [limits and exceptions](1-principles.md#152-limits-and-exceptions) to individual baseline violations. Keep new violations out of that baseline, obtain approval for reduced protection and handle style suggestions under section 3.6.

## 4.3 Long-term requirements and temporary measures

Keep goal and key-design approval, formal independent review, actual verification, architecture constraints and test protection.

Remove a temporary measure only when equivalent native behavior meets the project criteria in repeated live checks and the requirements owner approves. Verify the original fault, valid paths and lasting protection under section 4.2. For interruptions or unknown outcomes, verify lookup of the original operation, prevention of duplicate effects and recovery.

| Temporary measure | Removal conditions |
| --- | --- |
| Waiting for trust prompts and detecting session readiness | The tool explicitly reports state, session, and receipt. Repeated live checks lose no tasks and preserve the user's trust decision. |
| Input mutual exclusion and no resend for unknown results | Native behavior covers every collaboration entry and session restart, queries the original operation, prevents duplicate side effects, and stops input on failure. |
| Check, approval, and notification adapters | Native behavior provides equivalent blocking, feedback, stable identity, deduplication, and recovery. Notifications do not grant authorization. |

## 4.4 Improving and maintaining the standard

Update the original task record with new findings, causes, protection, sources and unverified items. Briefly note when nothing new was found. Keep unverified suggestions as proposals.

For material agent-skill or workflow changes, compare representative tasks on a limited scope. Fix the goals, inputs and acceptance criteria. Record tool, model and environment differences. Blind the reviewer to candidate names where feasible. Examine:

- Delivery quality, elapsed time, integration and rework costs, and whether users can find results, risks and next steps.
- Input, cached input and output tokens and cost across all agents. Use available raw data. Keep underfunded, unbilled or uncertain conclusions unverified.
- Actual runtime and waiting from existing logs. Distinguish total elapsed time, process duration and gaps. Model and tool timings may overlap, and API duration can include several costs. Mark unattributed time unknown.
- Unnecessary edits prompted by false findings, duplicated reading, forms or handoffs, unchanged reruns, fragmented approvals and checks added solely for a report. Confirm protection remains effective when removing extra work.

Use existing records. Demonstrate benefits with [measurements](1-principles.md#133-root-causes-and-related-defects). File counts, reply length and self-reported compliance cannot establish effectiveness on their own.

Select trials of design comparison, backlog management or early verification according to the goal. To assess delivery speed, measure from the agreed start to actual acceptance and compare review and verification waits, rework, and related post-acceptance defects in the same observation window. Leave benefits unverified without comparable records. Verify actual usage scenarios under [verification and acceptance](3-workflow/3.7-verification-and-acceptance.md).

Before a trial, agree on goals, measurement rules, scope and stop conditions, and check authorization. If performance regresses, benefit falls short or conditions differ, retain the current practice, record the reason and decide whether to recheck or end the trial.

Generalizing project experience requires independent evidence from at least two different projects. Revise the existing clause with a practice that can catch the failure again. Put examples alongside it and follow section 4.2 for automated checks. State applicability, cost and risk. Complete the scoped trial, independent review and requirements-owner approval before adoption. Reducing checks requires applicable approval. If protection fails, stop the trial immediately and recheck under the original requirements.

Record the exact release content, approval scope, results and activation procedure. Each project chooses its adopted version. Remove superseded active instructions and broken links while retaining evidence supporting current conclusions.
