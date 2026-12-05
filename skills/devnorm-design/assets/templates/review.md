# Independent review record

Under [independent review](../../references/standard/3-workflow/3.6-independent-review.md), append the primary reviewer's current decision beside the original task item. Cite existing requirements, inputs and logs. Retain formal receipts and signatures where required.

## Stage decision

- <Scope, exact base and candidate, reviewer and time. For design, state trade-offs and criteria. For implementation, exercise the critical paths and trace the full diff. For acceptance, verify the actual entry. For integration, cite trusted results on the [exact combination](../../references/standard/3-workflow/integration.md).>
- <A known mandatory failure fails this stage. List other missing evidence and its owner. Without a known failure, missing mandatory evidence leaves the stage pending. Pass only with complete evidence meeting the criteria. Separate probe errors from product faults and identify firsthand or cited results.>
- <Next owner, blocked action and resumption condition. Refer a remaining metric shortfall to its rule owner. Record full-check status separately.>

## Evidence and re-review

Retain the original failure. After repair, replay it and check affected paths. Cite other [valid evidence](../../references/standard/3-workflow/evidence-retention.md). Re-review affected design if a critical commitment or assumption changes. Run independent probes in an isolated copy. The new non-author primary reviewer signs the new candidate, exercises affected paths and may cite other valid evidence when the original reviewer contributed code or assertions.
