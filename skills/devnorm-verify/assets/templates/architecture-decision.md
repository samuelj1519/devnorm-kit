# Architecture decision: <short title>

Under [requirements and design](../../references/standard/3-workflow/3.2-requirements-and-design.md), record the commitments, shared interfaces, trust boundaries, data writes or recovery responsibilities at stake. Implementers choose reversible details within approved scope.

- **Basis.** Real task, current contract, constraints, sources and the main unknown before the decision.
- **Choice.** Compare feasible options in the same situation. What observation changed the trade-off? Who will maintain the choice?
- **Impact.** Old and new callers, read and write authority, worst external effect, observation and recovery, cost of replacement or exit.
- **Verification.** Independent criteria, actual entry, valid and violating cases, gaps and recheck trigger.
- **Decision and history.** Stable ID, version, requirements owner, approval source and scope, pending/accepted/superseded status, prior record and effective date.

Reference the current decision from each task. When the commitment or the ability to recover changes, its owner reopens the decision and identifies the affected design and evidence.
