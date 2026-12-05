# <Module> (current <version>)

Maintain the decision on the real task under the [workflow](../../references/standard/3-development-workflow.md). Keep one source for facts within the approved scope.

## Current decision (<version>, <date>)

<Who encounters the obstacle, in what situation, using which workaround, at what cost? Describe an observable improvement and behavior to preserve. Pin the task, plan version, status, owner and approval scope.>

## Contracts

<Which unknown could change the design? Compare feasible options on the same material, including manual work or existing tools where relevant. Record the smallest distinguishing experiment, expected difference and observation. Choose a one-off service, reusable capability or maintained product.>

<Who can approve hard-to-reverse decisions? Identify stable interfaces, data and external write ownership, compatibility, recovery and lookup for unknown outcomes. Identify the affected prototype, implementation and acceptance.>

For example, a customer confirmed an older asset. Use the same order to compare packing the latest version with packing the confirmed list. Inspect file versions inside the package. Observe a second order to see whether the operator still has to search message history.

## Verification and unresolved issues

| Critical behavior or risk | Independent expectation and source | Run entry and observation | Required stage, open question and owner |
| --- | --- | --- | --- |
| <new, changed or retained commitment> | <user confirmation, contract or independent sample> | <condition, action, result and effects> | <when required and what would change the next action> |

When applicable, evaluate performance with comparable load and environment and compatibility with a supported old client. Plan separate observations for implementation, running artifact, user task completion and actual benefit.

## State modeling and design review

Assess applicability under [section 3.2.1](../../references/standard/3-workflow/3.2-requirements-and-design.md#321-plan-state-modeling-and-review). For interleaving states, external effects or recovery, use the [state modeling method](../../references/methods/statechart/METHOD.md) on the exact model.

- Inputs and boundaries — Plan, model, configuration, chart and report versions; states, events, finite bounds, assumptions and unchecked areas.
- Counterexamples and progress — Normal, failed and unknown paths; exits, deadlocks, termination and reachability; TLC command, exit, deliberate fault, shortest failing trace, counterexamples for candidate replay and [model checks to reuse or rerun](../../references/standard/3-workflow/3.2-requirements-and-design.md#when-to-reuse-model-evidence).
- Decision — A non-author follows chart branches and checks responsibilities, then records pass, fail or pending. Identify what to replay at the implementation entry, its owner and which changes require re-review.

## Change record

| Version and date | Original decision, basis for change and approver | Superseded scope and downstream review |
| --- | --- | --- |
| <version> | <original statement or source, approval scope> | <affected behaviors, model and callers> |

## Prototype and detailed-design overrides

When a prototype conflicts with an approved decision, identify both versions, the affected behavior and scope, and the authorized resolution. Hold implementation that depends on the disputed choice.

## Optional read-only preparation for delegation

Delegate only independent investigations or work with clear ownership. Name permitted inputs, the question to distinguish, evidence to return and the original budget.
