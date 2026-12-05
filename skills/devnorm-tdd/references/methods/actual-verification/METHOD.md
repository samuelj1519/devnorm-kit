# Runtime verification

When explicitly asked to create or maintain project verification tooling, read [verification maintenance](references/maintenance.md). Normal acceptance does not automatically create tools.

## Scope and inputs

Pin the candidate, affected behaviors and callers, target environment and mandatory checks in the original task. Inspect existing evidence first. Obtain required observations that depend on actual users, services or native platforms at the corresponding entry. Check authority, budget and stop conditions for real data, models, accounts and sends.

## Select the actual entry

Drive a CLI or service through its public command or API and check the contracted outputs, exit status, files or persistent effects. Drive a UI in the target browser or actual native build. Select affected states under [UI acceptance](../../standard/5-interaction-and-interface/5.8-ui-acceptance.md). Attribute static, simulated, browser and native results to their actual scope.

## Procedure

1. Confirm the running candidate, tools, directories and ownership of processes and services. Exercise affected normal, failure and recovery paths and project-required checks against independent expectations. Wait for an observable terminal state on asynchronous work.
2. Replay the original failure and check the user's next action. For a previously obscured button, find and activate it at the original narrow width and observe the result. Expand to affected entries if shared layout or focus order changed. Investigate uncertain impact. When a failure leaves persistent state, [replay the next action](../../standard/3-workflow/3.7-verification-and-acceptance.md#verifying-the-next-action-after-a-failure).
3. For critical protection, verify the intended assertion catches the original fault or a runnable faulty variant. Fix a broken probe or tool before judging behavior. The reviewer personally runs key paths and [reuses applicable evidence](../../standard/3-workflow/evidence-retention.md) for other checks. Link raw logs, environment, tested version and gaps in the original record. Clean up owned resources under project rules.

## Completion and stopping

Pass the applicable acceptance stage when required behavior meets expectations in the target environment with actual evidence. If tools, login, environment or authority are missing, mark only a confirmed unstarted check `not_run`. For an operation already or possibly sent, keep its ID and mark the outcome unknown. Record an unstarted lookup separately and leave dependent acceptance pending. Query the original ID when read access returns. Return product faults for repair and changed acceptance semantics to design. Check authority separately for commits, external sends and release.

## Source and adaptation

Combines pinned Cursor Team Kit control-cli, control-ui, and verify-this. Keeps real entry and public-result verification, organized by product type. Removes fixed environment, automatic commit, and implicit release assumptions.
