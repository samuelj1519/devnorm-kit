# Independent review record

Add the stage decision to the existing task record. Link the current design, verification plan and logs. The reviewer records their own conclusion under [independent review](../../references/standard/3-workflow/3.6-independent-review.md).

| Stage | Decision |
| --- | --- |
| Design review | Do the goal, product principles, critical behaviors and acceptance criteria support starting implementation? Are trade-offs and feasibility assumptions resolved? Where a model applies, cite property checks, chart review and scenarios to replay. |
| Implementation review | Does the exact candidate deliver the approved behavior and meet applicable mandatory requirements? Trace the design to public entries and observed results, then inspect the full diff for additional entries, writes and omissions. |
| Actual acceptance | Can the user or caller complete the task in the agreed environment with the intended artifact? Do side effects and recovery match expectations? |
| Integration | Have required reviews and acceptance passed, and did [trusted full checks](../../references/standard/3-workflow/integration.md) pass for the exact combination of the current target and candidate? |

## Stage decision

- Stage, scope and exact inputs: <task and rules, design and test design, base, candidate or combination, relevant environment and artifact versions or hashes>
- Reviewer: <non-author, session, time, first review or re-review. Name the critical paths run personally and the executors of any cited results.>
- Conclusion: <pass / fail / pending, actions that may proceed, dependent action on hold and condition for resuming it>

Fail the stage for a confirmed mandatory violation or a failed required check. Keep it pending when required evidence is missing or the result is unknown. For each blocker, cite the requirement, observed discrepancy or missing evidence, impact and raw log. Record optional suggestions as needed.

## Evidence and re-review

Add the observations, executor, exit status and raw evidence to the corresponding scenarios in the verification plan. Identify real environments, simulated results and checks not run with their reasons. Consult the [manual review checklist](../../references/standard/1-principles.md#17-manual-review-checklist) as applicable. Review test changes and preserved protections, and check that critical assertions detect a runnable faulty version. Record approved reductions in checks or safeguards.

A reviewer may write temporary probes in an isolated copy for independent evidence. If a probe, assertion or repair enters the candidate, a non-author reviews that change. For re-review, record the exact new candidate, replay of original failures, new differences and affected scenarios. Carry the cumulative budget forward. Re-review the affected design first when critical commitments or assumptions change.
