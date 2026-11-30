# Defect diagnosis

## Scope and inputs

Use for wrong output, exceptions, failing tests, hangs, or performance regression. Fix the version, minimal failing input, expected/actual behavior, allowed files, and cumulative budget.

## Procedure

1. Independently replay the reported operation. Record the expected outcome, command, environment, input, exit code, and raw output. Distinguish product, test or probe, dependency, and permission failures. Preserve what prevents the user from finishing when reducing the reproduction. Gather missing conditions if the failure cannot be reproduced.
2. Trace data and state to the first contract violation and follow its effect through to the user's outcome. If interruption is allowed, find where recovery or isolation should have worked. At each relevant boundary, identify the owner, the evidence left behind, and what the next attempt can read. Use callers, logs, or low-risk experiments to distinguish explanations.
3. State the current explanation, evidence, and possible refutation. Change only what tests it. After two substantive repairs on the same premise fail, test that premise directly before choosing another design.
4. Repair the cause where the existing code can enforce the contract. If entries duplicate a decision or a failure affects other operations, use the [architecture guidance](../../standard/3-workflow/3.2-requirements-and-design.md#existing-architecture-and-current-constraints) to identify the shared responsibility. Keep guards for legitimate states. Do not hide failures by swallowing errors, relaxing limits, or skipping affected behavior.
5. Choose the cheapest behavior check that prevents recurrence. A cheap local target may start with a failing test. Integration/native defects rely on actual replay. Prove critical checks fail against runnable old logic or removed protection in an isolated copy.
6. Replay the original input and check the affected paths. When the failure leaves state that affects later operations, [verify the user's next action](../../standard/3-workflow/3.7-verification-and-acceptance.md#verifying-the-next-action-after-a-failure). Use [performance measurement](../benchmark/METHOD.md) for performance and [runtime verification](../actual-verification/METHOD.md) for async/UI completion signals.

## Completion and stopping

The original defect is reproduced and repaired on the exact version, regression protection detects incorrect behavior, and applicable paths pass. Preserve original failure and real repair counts. Return at exhausted budget, changed critical assumptions, or unapproved files. New tasks, executors, and rollback do not reset budget.

## Source and adaptation

Adapted from pinned Matt Pocock diagnosing-bugs. Retains replayable hypothesis testing, root-cause repairs, and behavior verification. Adds the standard premise check, cumulative budget, and stops, without fixed delegation.
