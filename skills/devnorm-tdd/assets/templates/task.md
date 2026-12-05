# Task brief template (1.0 draft)

Use these fields for gaps in the original task. Proceed when the existing issue or [short brief](task-short.md) already supports the decision. Fill only selected fields in that record.

## <Task ID>: <observable outcome>

- Owner and authority — Who owns the user outcome, product trade-offs and external effects? Identify the executor, write location and, for a candidate to be delivered, its non-author reviewer.
- Exact inputs — Adopted standard and project rules, plan and approval versions, comparison base and, when delivering a candidate, its commit or file digests.
- Current decision — Known facts, uncertainty, next action, result that would change it, and stop condition.
- Shared budget — Task-wide time, calls or spending limit, known usage and confirmed balance. Keep separate grants on their actions and preserve unknown history at handoff.

## Goal and scope

<Who is blocked doing what? What would improve the next attempt and what must never happen? Where can we observe it? How far may this work go?>

<Why deliver a one-off service, reusable capability or maintained product? If an existing method solves the task, record the observed outcome and close.>

## Integration contracts

<Supported callers, interfaces, data owners, compatibility and recovery. For parallel work identify independent inputs and checks, the single writer for shared state, and handoff conditions.>

## Allowed files

<Working location, ownership of existing work, allowed files and prohibited operations. Record the exact Git target and existing authority for commit, integration, push and release separately.>

## Verification plan

Cite existing verification rows. Add new or changed behaviors under [task planning](../../references/standard/3-workflow/3.3-task-planning.md). Share a row for constraints verified along the same path.

| User situation or shared constraint | Action and real observation point | Independent expectation and forbidden effects | Stage, owner, actual outcome and raw log |
| --- | --- | --- | --- |
| <starting conditions, retained old behavior> | <command, old client, real use> | <existing contract, customer list, old release behavior, user choice> | <version, executor, exit, effect or gap> |

For a decision-changing unknown, record one small experiment with inputs, possible observations and the decision for each. For an applicable model record the counterexample and implementation entry for replay. Use [interface acceptance](../../references/standard/5-interaction-and-interface/5.8-ui-acceptance.md) for UI work. Honor existing assertions, gates and stricter project requirements. Reductions need the authorized owner's approval and replacement protection.

## Independent review and acceptance

<For a candidate to be delivered, the non-author primary reviewer cites firsthand and reused evidence on the original item and adds the stage decision, blocker and resumption condition. Retain required signatures separately. Use [review record](review.md) fields as needed.>

## Isolation, authorization, and stopping

- Execution and external effects — Isolation of data, accounts, databases, queues, interactive input and environments. Document permitted scope, calls, timeout and cost for real models and external actions. Hold the input lock when required under the [execution environment](../../references/standard/3-workflow/3.4-execution-environment.md).
- Interruption and recovery — Last confirmed state, original operation ID, query entry, unconfirmed cost, held actions and independent work that may continue.
- Temporary resources — Directories, processes, temporary permissions, owners, later consumers and release criteria. Check restoration after cleanup.

## Acceptance result

<Append the observed scope and result, relation to the deliverable, and links to original failure and replay records. State the reason for and impact of gaps.>

<Give evidence for implemented behavior, the running target version, user task completion and actual benefit. Identify an owner and follow-up for later observations. Record completed Git operations and objects. Use the [exact combination](../../references/standard/3-workflow/integration.md) before integration.>

## Return conditions for delegated work

<Why delegate, exact inputs, single-writer scope, permitted actions, shared budget, expected observations and when to return. Preserve originals and hand back work outside authority, repeated rework and unknown external outcomes.>

## Applicable pre-implementation review

<Material changes to core user journeys, commitments or critical guarantees, and irreversible effects need an independent non-author decision on the exact design, architecture, test plan and applicable model under [design review](../../references/standard/3-workflow/3.2-requirements-and-design.md). Hold dependent implementation when approval is invalidated.>
