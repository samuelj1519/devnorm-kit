# <Module> (current <version>)

Maintain the current plan under the [workflow](../../references/standard/3-development-workflow.md).

## Current decision (<version>, <date>)

<Identify the user, situation, task, current obstacle and expected improvement. State the scope, applicable product principles, known facts and constraints.>

- Standard: <approved DevNorm version and package artifactHash or source commit>; project rules: <path and version>
- Status: <approved / pending / draft>; approval source and scope: <exact reference or unknown>
- Downstream versions: <compatible prototype, detailed design, task, test, and model versions>

## Contracts

<Explain each decision. For product trade-offs, compare the steps, feedback and recovery on the same user path. Identify ownership of state and writes, affected interfaces, and handling for failures and unknown outcomes.>

## Verification and unresolved issues

<For each new, changed or retained critical behavior, record starting conditions, action, expected results and effects, observation point and stage requiring evidence. Identify relevant data and versions for compatibility or recovery, and the load, environment and threshold for a performance target. Verify assumptions that determine whether work can start. Add actual evidence to this record as it becomes available.>

## State modeling and design review

Assess applicability under [section 3.2.1](../../references/standard/3-workflow/3.2-requirements-and-design.md#321-plan-state-modeling-and-review). If applicable, use the [state-modeling method](../../references/methods/statechart/METHOD.md) to check the existing tools and run the controlled entry. Explain N/A where applicable.

- Applicability: <complex transitions, event interleavings, consistency risk, or N/A reason>
- Scope: <states, events, transitions, invariants, termination, bounds, assumptions>
- Correspondence: <exact plan, model, config, chart, and report versions>
- TLC: <rerun command, actual exit, each property, deadlock, termination, reachability, unchecked items>
- Chart review: <reviewer, normal/abnormal paths, exits, returns, responsibilities, conflicts, chart omissions>
- Counterexamples: <model or design defect, original failure, repair, rerun, remaining blockers>
- Decision: <pass / fail / incomplete, confirmation of critical semantics, implementation conditions>
- Implementation: <model/code entry mappings, model reruns and key counterexamples, side effects and valid outcomes observed through public entries, and re-review after state-contract changes>

## Prototype and detailed-design overrides

| Old clause and version | New clause and approval scope | Retained behavior, replacement, and downstream impact |
| --- | --- | --- |
| <value or N/A> | <value> | <value> |

## Change record

| Version and date | Proposer and approver | Original statement or complete original record | Superseded scope and changes |
| --- | --- | --- | --- |
| <version/date> | <role> | <exact source; preserve original wording> | <changes and affected tasks/models> |

Keep the active decision in the body. Preserve original statements in this table or an explicit historical record. Historical content is not an execution target.

## Optional read-only preparation for delegation

<Read the existing implementation, then state goal, scope, steps, acceptance, and return conditions. Select an executor by capability and total cost.>
