# Development workflow overview

Use [task classification](3-workflow/3.1-task-classification.md#31-task-classification) to identify safeguards. Then select the current decision. The diagram shows possible transitions. Dependent implementation needs applicable prior design, architecture and model review. External delivery requires authorization, evidence and gates for that action.

```mermaid
stateDiagram-v2
    Select: Choose the action that changes the decision
    Observe: Observe use or compare prototypes
    Build: Run an isolated experiment or implement
    Check: Compare independent expectations and required evidence
    Deliver: Deliver within authority and observe effects
    Hold: Hold dependent action
    Close: Complete delivery or stop
    Unknown: External outcome unknown
    [*] --> Select
    Select --> Observe: Obstacle or trade-off unclear
    Observe --> Close: Existing method solved the task and result was checked
    Observe --> Select: Observation changes the choice
    Select --> Build: Problem and scope known
    Build --> Check: Candidate or observation available
    Check --> Select: Specific gap and authority to act
    Check --> Hold: Evidence or allowance missing
    Hold --> Select: Missing prerequisite restored within authority and budget
    Check --> Close: Local delivery complete
    Check --> Deliver: External delivery authorized and gates met
    Deliver --> Hold: Known stop condition reached
    Deliver --> Unknown: Request issued but result unknown
    Unknown --> Close: Target effect confirmed and handed over
    Unknown --> Hold: Failure confirmed or compensation needs authority
    Unknown --> Deliver: Lookup completed and the original operation qualifies for retry
    Unknown --> Unknown: Outcome unresolved and retry conditions unmet
    Deliver --> Select: New product question in use
    Deliver --> Close: Effect confirmed and handed over
    Close --> [*]
```

A failing gate still blocks its registered action. Close extra testing when the gap is explained and no behavior is missing. If the cause remains unknown at the limit, pause the investigation and name the missing evidence and owner. In either state duplicates start no calls. Handle new evidence or authority under the [dispatch rules](3-workflow/3.3-task-planning.md#metrics-and-automatic-dispatch).

Query an uncertain operation by its original ID. If all earlier attempts are confirmed to have had no effect and can no longer take effect, or the outcome is still unknown but a retry with the original key cannot duplicate the effect at the target, verify all [execution controls](3-workflow/3.4-execution-environment.md#enforcing-call-limits), authority and budget before retrying. Otherwise retain the unknown outcome.

## Classification and integration checks

The formal branch in this model shows a task with an integration target. Formal work without such a target can close after the applicable checks. Any update to an integration target, including direct commits or pushes, requires full checks for the exact combination. Ordinary task-branch commits use staged quick checks. [Verification provenance](../provenance.md).

```mermaid
---
title: Task execution
---
stateDiagram-v2
  s0: 3.1 Classify task
  s1: Abandon and notify
  s2: Block and notify
  s3: Standard workflow
  s4: 3.1 Direct low-risk work
  s5: Complete
  s6: 3.8 Full checks before merge
  [*] --> s0
  s0 --> s1: Decide not to proceed
  s0 --> s2: Preserve state and notify
  s0 --> s3: Prepare required plan
  s0 --> s4: No mandatory plan brief or separate review
  s3 --> s2: Preserve state and notify
  s4 --> s0: Risk requires standard workflow
  s4 --> s2: Preserve state and notify
  s4 --> s5: Necessary checks and a brief result
  s4 --> s6: Actual merge required
  s6 --> s2: Preserve state and notify
  s6 --> s5: Complete remaining work
  s3 --> s6: Verification complete
  s3 --> s0: Continue workflow
```

Verify authorized Git actions under [Git closeout](3-workflow/3.8-integration-and-completion.md#git-closeout). Trial and revisit workflow improvements under [periodic review](4-periodic-review.md).
