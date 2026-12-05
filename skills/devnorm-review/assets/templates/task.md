# Task brief template (1.0 draft)

Use under the [development workflow](../../references/standard/3-development-workflow.md). Formal tasks prefer the [short brief](task-short.md) and use applicable sections here when more detail is needed. Simple tasks need no brief. Expand fields by applicable risk within the existing authoritative task record, without duplicating the six-field brief or development/acceptance/review records. Replace placeholders and save in the project's task directory, satisfying its checker fields.

## <Task ID>: <observable outcome>

- Status: <pending / active / independent review / recheck / approval / completed scope>
- Standard: DevNorm <approved version> at <package artifactHash or full source commit>; project rules: <path/version>
- Task type: <design / prototype / implementation / review / recheck / integration>
- Change impact: <affected core user workflow, product commitment, contract or critical guarantee, evidence of impact and recoverability, applicable prior review>
- Checks: <link the [verification plan](#verification-plan), stricter project rules and any applicable exception approvals>
- Milestone: <name/boundary or N/A>
- Implementer: <one role/session>; primary reviewer: <non-author ID; fresh first review, then continuation; or pending assignment>
- Working location: <absolute path, branch, writer, reason>
- Semantic review unit: <complete behavior, related invariants, tests, and docs; separate from subtasks/commits; final combination verified separately>
- Fixed task base: <full 40-character SHA>; review candidate: <full SHA or file manifest/hashes if uncommitted>
- Plan module: <exact path/version>; consistency check: <match/conflict>
- Prototype/design: <cite the existing prototype or design version and approval. For a new UI question without a usable reference, identify the prototype needed. For a product without a UI, record N/A and the reason>
- Preconditions: <interfaces/tasks/fixed versions or none>
- Skills/tools: <allowed capabilities, actual tool/model, limits/remaining quota or unknown>
- Git authorization: <draft edits / commit / named push or PR / named integration; apply existing authorization separately, without inferring it from implementation>
- Git execution: <inherited project policy; remote/source commit/target ref, ownership of existing staged and working-tree changes, tested/intended commit versions, necessary policy differences; follow the [collaboration standard](../../references/standard/6-version-control.md)>
- Architecture/current decisions: <paths, hashes, approval scope>
- Plan state review: <section 3.2.1 applicability, plan/model versions, TLC and chart review; complete applicable checks before implementation dispatch>
- Rework/wait limits: <agree rounds, runtime, and resources beforehand; failures/timeouts/recovery/replacements accumulate; no copied model-example budgets>
- Test changes: <none or location/reason/original protection; preserve protection and review separately>

## Goal and scope

<User or caller, actual task, current obstacle, intended improvement, applicable product principles and scope.>

## Integration contracts

The coordinator defines:

- <signature, inputs/outputs/errors, state owner, version, callers>
- <one integration owner for shared files, locks, and generated output; stop point for missing preconditions>

## Allowed files

- <path>
- <path>

- Check/limit changes: <none or proposed reduction, reason, replacement protection, requirements-owner approval; no author self-approval>
- Existing assertions: <necessary spec change, approval, assigned test owner; preserve until approved>

## Verification plan

Use [task planning](../../references/standard/3-workflow/3.3-task-planning.md) to choose scenarios for new, changed and retained critical behavior. Before implementation, agree on the initial conditions, action, expected results and side effects, observation point and stage requiring evidence. Record the command, pass condition and owner for each subtask or shared constraint. Add actual evidence to the same row.

Use applicable [task-specific methods](../../references/standard/3-workflow/3.5-implementation.md#351-task-specific-methods). Record a refactor behavior baseline, batch sample, or performance comparison only when applicable. For observable uncertainty, record a minimal experiment's input, expectation, and observation.

| Critical behavior and conditions | Action and observation point | Expected result, side effects or prohibited outcome | Required stage, owner and evidence |
| --- | --- | --- | --- |
| <user situation or caller subject to the constraint> | <real action, command or assertion> | <observable differences between success, failure and recovery> | <implementation review or actual acceptance, exact inputs, actual result and raw log> |

For defects and critical protections, keep applicable faulty examples and replay results after repair. For applicable models, record property checks, code correspondence and public-entry replay. Before updating an integration target, use [integration](../../references/standard/3-workflow/integration.md) to record the exact combination, full-check command, one initiator and trusted result.

For UI work, map the applicable [acceptance checks](../../references/standard/5-interaction-and-interface/5.8-ui-acceptance.md) to affected user paths and share evidence where valid. Explain inapplicable scope and mark required unrun checks `not_run`.

Obtain approval for additional check reductions. For real models or real data, record authorization, usage counts, input and output limits, timeout and how failures count. Without authorization, use fictional samples or test substitutes.

## Independent review and acceptance

- <Reviewer, independence, critical paths run personally, executor of cited results and exact tested version.>
- <Record separate decisions for design, implementation, actual acceptance and integration, with the evidence for each. A mandatory violation or failed required check fails the stage. Missing required evidence leaves it pending.>
- <Recheck owner, exact combined tree, local integration scope, recheck after source/environment change or conflict>
- <Separate delivered artifact, native app, real backend, and model checks; keep missing execution not_run>

## Isolation, authorization, and stopping

- Test data: <fictional generation or temporary read-only copy; original protection>
- Temporary resources: <exact roots, owner/process/source/target, later consumers, cleanup authority, retained evidence>
- Collaboration input: <[section 3.4](../../references/standard/3-workflow/3.4-execution-environment.md#34-execution-environment) acquire/hold/release owner and target, launch batch/time; approved equivalent evidence or stop if absent>
- Restricted actions: <approved or unapproved dependencies, permissions, installation, real reads/writes, deletion, sends, push>
- Stop conditions: <scope/version conflict, missing dependency, uncertain identity, unknown side effect, failed checks or isolation>
- GUI authorization: <project per-action CUA scope or N/A; no automatic renewal>

For work arising from a periodic review, link the original finding and follow-up. Aggregate quality measures under [periodic review](../../references/standard/4-periodic-review.md).

## Acceptance result

- Tested inputs: <link the recorded task base, candidate or combination tree. Add actual input hashes, executor/session, start/end times and time zone>
- Execution results: <cite the actual commands or actions, exit codes, original logs, initial failures and reruns in each applicable verification-plan item>
- Independent review/recheck: <reports, tested-tree/artifact relation; state incompleteness>
- Unrun/unknown/N/A: <item, reason, effect, next owner>
- Outcome/next step: <verified scope, pending approval/integration/delivery>
- Temporary resources: <actual cleanup, retained items, owners>
- Lessons: <For a fault or recurring problem, use [lessons](lessons.md) to record its failure mechanism and prevention check.>

Update owner and progress when executors change. Link original logs.

## Return conditions for delegated work

Complete this section only after delegation is justified.

1. Return conditions: <same defect after the agreed substantive-repair count; unapproved files/interfaces/permissions; ambiguous requirements or preconditions. Agree counts beforehand. Separate reruns, environment failures, and expected negative probes.>
2. Stop and record: <stop writing; record exact version, directory, original error/log, attempted repairs, affected files, decisions needed. Query the original operation for unknown outcomes.>
3. Resolution and follow-up: <coordinator distinguishes plan, code, environment, and permissions, assigns repairs, and obtains out-of-scope approval. Review total cost, usage, and quality at the observation point agreed before adoption. Keep unknowns unknown.>

After a plan changes implementation, acceptance, or permissions, record the new version and recheck affected areas. Repeated returns require a different split or one executor. Budgets accumulate continuously. Planning reads implementation without editing it, but may write plans. A session that edited implementation cannot independently review the same task.

## Applicable pre-implementation review

When a change affects a core user workflow, product commitment or critical guarantee, or introduces irreversible real effects, obtain non-author review first under [requirements and design](../../references/standard/3-workflow/3.2-requirements-and-design.md). Reference the exact design, applicable architecture, test design, conclusions and open issues in this brief. Start dependent implementation after blockers are resolved.
