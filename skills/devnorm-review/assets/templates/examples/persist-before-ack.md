# Persist before acknowledging a message

Example task: after submitting an order and losing its acknowledgment, a customer retries to recover that same order. Compare the existing order contract with independent storage-write records. Retain the design-model result and actual candidate execution as separate evidence.

## Key commitments

The consumer handles each event under a stable message ID. It acknowledges the message, or sends an ACK, after transaction commit. If the commit outcome is unknown, query by the original ID first. For the business record in this example, redelivery leaves one record and one effective write. Confirm the real consumer and database boundaries in the plan.

The supported old release in this example reads the current compatible format. Keep writes in that format during mixed deployment. If the old release cannot read a new format, stop increasing exposure and verify a compatibility change or authorized containment before acting.

## Evidence before implementation

Use the [state-modeling method](../../../references/methods/statechart/METHOD.md) to check that an ACK requires persistence and a message ID takes effect at most once. Check successful completion, an unknown commit outcome, redelivery after a lost ACK and safe termination. An ACK before persistence should violate the invariant if the write fails. The non-author reviewer checks the exact plan, model, counterexamples and compatibility assumptions. Pin the original required-property evidence and identify the counterexamples to replay on the new candidate.

## Evidence after implementation

Send a message through the actual consumer entry in an isolated environment. Let the first commit succeed and lose its ACK. Redeliver the message under the same ID. Check persisted record count, effective write count and the observed ACK, then read back supported old data. Verify that the same fixture fails with an ACK-before-write or duplicate-write implementation. If the model inputs and implementation mapping are unchanged, [reuse the prior run](../../../references/standard/3-workflow/3.2-requirements-and-design.md#when-to-reuse-model-evidence). Moving the ACK before the write changes the order: review the design first, then exercise the affected properties and replay that path. Link candidate observations, independent findings and gaps. Verify the current exact combination before integration.
