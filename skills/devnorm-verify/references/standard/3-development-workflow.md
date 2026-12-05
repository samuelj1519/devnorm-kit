# 3. Development workflow

Start with one real task. Identify the user, obstacle, observable improvement and authorized scope. Choose the next action from current facts. Resolve the uncertainty most likely to change the decision and reuse sufficient evidence. The outcome can be a one-time service, a reusable command or a maintained product.

| Decision | Smallest useful action | When to proceed or stop |
| --- | --- | --- |
| Where is the obstacle? | Watch a recent user task or inspect its original failure. | Identify a worthwhile change or stop if the current method suffices. |
| Which design works better? | Try two approaches with the same input. A manual service can be a trial. | Use a distinguishing observation. The authorized owner decides product trade-offs. |
| Which explanation fits? | Run a bounded experiment that can rule one out. | Implement once the premise is established or revise the decision. |
| Are behavior and scope known? | Connect the actual entry to the final effect. | Run agreed checks and route independent review by impact. |
| Will real users or data be affected? | Confirm target, artifact, authorization and recovery. | Read back the external result before deciding whether to expand. |
| Did the change help? | Observe the next agreed use. | Keep, adjust, withdraw or finish. Schedule a follow-up when actual use is pending. |

Enter at the applicable decision and revisit it when observations change. During an incident, contain the effect within existing authority first. Record implementation, target environment, user task and product effect separately. Hold dependent actions when evidence, permission or budget is missing and identify what permits resumption. See [project setup](2-project-setup.md) and the [workflow overview](3-workflow-overview.md).

## 3.1 Task classification

Use consequences, exposure and recoverability to choose direct work or formal review. [Task classification](3-workflow/3.1-task-classification.md)

## 3.2 Requirements and design

Set critical behavior, independent expectations and decisions needing prior review. [Requirements and design](3-workflow/3.2-requirements-and-design.md#design-and-test-design-review)

### 3.2.1 Plan state modeling and review

When concurrency, retry or recovery order affects the outcome, check transitions and counterexamples. [State modeling](3-workflow/3.2-requirements-and-design.md#321-plan-state-modeling-and-review)

## 3.3 Task brief and work allocation

Keep one record. Distinguish observations, gates and authorized work; define when work may continue. [Work allocation](3-workflow/3.3-task-planning.md)

## 3.4 Execution environment

Enforce scope and budget at execution. Isolate both the workspace and external effects. [Execution environment](3-workflow/3.4-execution-environment.md) and [agent permissions](3-workflow/3.4-execution-environment.md#341-agent-permission-provisioning)

## 3.5 Implementation and self-check

Exercise a complete path, then check faults, risks and affected existing behavior. [Implementation](3-workflow/3.5-implementation.md)

### 3.5.1 Task-specific methods

Select diagnosis, refactoring, batch work or benchmarking for the current question. [Methods](3-workflow/3.5-implementation.md#351-task-specific-methods)

### 3.5.2 Conditional test-driven development

Use a failing example for defined rules or cheaply reproducible defects. [Conditional TDD](3-workflow/3.5-implementation.md#352-conditional-test-driven-development)

## 3.6 Independent review

Use agreed expectations and firsthand observations to identify specific violations, missing evidence and the next owner. [Review](3-workflow/3.6-independent-review.md) and [trusted verification](3-workflow/3.6-independent-review.md#361-exact-candidate-and-trusted-re-verification)

## 3.7 Verification and acceptance

Verify the actual product and applicable recovery behavior. Observe value in real use separately. [Verification and acceptance](3-workflow/3.7-verification-and-acceptance.md)

## 3.8 Merge and completion

Use the [integration procedure](3-workflow/integration.md) for an integration target. Report the observed outcome, limitations and recovery entry. [Closeout](3-workflow/3.8-integration-and-completion.md)
