# 3. Development workflow

Use [task classification](3-workflow/3.1-task-classification.md) to select a workflow. Locate the current stage in the [overview](3-workflow-overview.md). Complete [project setup](2-project-setup.md) for a new adoption.

Formal work follows evidence dependencies. Design approval allows dependent implementation. Implementation review checks the candidate against the plan. Acceptance confirms users can finish the task in the agreed environment. Integration checks the exact target and candidate. Record pass, failure or pending for each applicable stage and share valid evidence. When the agreed waiting or rework limit is reached, record `BLOCKED`, notify the coordinator and keep the recovery conditions.

## 3.1 Task classification

Decide whether the change can proceed directly. If impact is unknown, pause affected writes and investigate. [Task classification](3-workflow/3.1-task-classification.md)

## 3.2 Requirements and design

Define critical behaviors, expectations and verification methods. Identify the design decisions that require prior non-author review. [Requirements and design](3-workflow/3.2-requirements-and-design.md#design-and-test-design-review)

### 3.2.1 Plan state modeling and review

[Read details](3-workflow/3.2-requirements-and-design.md#321-plan-state-modeling-and-review).

## 3.3 Task brief and work allocation

[Read this section](3-workflow/3.3-task-planning.md).

## 3.4 Execution environment

[Read this section](3-workflow/3.4-execution-environment.md). For permission provisioning when dispatching other assistants, see [section 3.4.1](3-workflow/3.4-execution-environment.md#341-agent-permission-provisioning).

## 3.5 Implementation and self-check

[Read this section](3-workflow/3.5-implementation.md).

### 3.5.1 Task-specific methods

[Read details](3-workflow/3.5-implementation.md#351-task-specific-methods).

### 3.5.2 Conditional test-driven development

[Read details](3-workflow/3.5-implementation.md#352-conditional-test-driven-development).

## 3.6 Independent review

[Read this section](3-workflow/3.6-independent-review.md). For exact candidates and trusted re-verification, see [section 3.6.1](3-workflow/3.6-independent-review.md#361-exact-candidate-and-trusted-re-verification).

## 3.7 Verification and acceptance

[Read this section](3-workflow/3.7-verification-and-acceptance.md).

## 3.8 Merge and completion

Follow [integration](3-workflow/integration.md) when updating an integration target. Complete [documentation and Git closeout](3-workflow/3.8-integration-and-completion.md) before reporting completion.
