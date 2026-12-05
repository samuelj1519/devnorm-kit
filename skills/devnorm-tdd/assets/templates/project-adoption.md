# Project adoption

Reference [project setup](../../references/standard/2-project-setup.md) from existing repository rules. Record what a successor needs to start at a real entry point. Verify the minimum setup on one simple task, then extend it for actual project risks.

## AGENTS.md or equivalent entry

```markdown
This project adopts DevNorm <version and package digest or source commit>. Standard entry <path>.
Approved scope and local exceptions <record>. Project execution agreement <path>.
Start with the real task. Choose direct or formal work by impact. Choose observation, design, implementation, acceptance or stopping according to the current uncertainty.
Obtain applicable prior review for changed product commitments or irreversible effects. Check existing authority separately for committing, integrating, pushing and external sends.
Query the original operation if its outcome is unknown. Hold dependent work when required evidence is missing. Resume from the original task and shared budget after a session change.
```

## Roles and existing interfaces

<Who owns user outcomes, product or permission trade-offs, runtime operation and independent review? One person can cover several roles. Keep non-author decisions independent when required. Default to one owner for a task; define write boundaries when work runs in parallel.>

## Required project information

| Area | Project-specific facts |
| --- | --- |
| Context and execution | Current product agreements and exceptions, task record, main skill and required independent entries, applicable dependencies and licenses. A command using the actual user entry and an independent expectation for its outcome. |
| Data, authorization and isolation | Files, accounts, databases, queues and external targets in scope. Bound preview, real writes, installation, external sends and credential access. Identify shared-input lock owners, launch identity, stop on failure and approved equivalents. |
| Checks and admission | Commands, trusted tools and baselines for quick, focused, full, test-change protection and security checks. Inspect actual branch rules, hooks, CI, original failures and the stage they hold. Record policy drift and its owner. Honor active gates until an approved change takes effect and is verified. |
| Metrics and automatic dispatch | Identify the purpose, owner, approved trade-off and who bears its cost. Under [harness setup](../../references/standard/2-project-setup.md#23-tooling-and-environment) register metered actions and units, action and funding records, the deduplication boundary and any unguarded entries. |
| Delivery and recovery | Local or remote default, repository, actual destination, refs, branch writers, merge method, authorized accounts, commit format, tag and cleanup policy. Cite [push authority](../../references/standard/6-version-control/6.4-pushes-and-pull-requests.md#push-authorization) and scope. For production add the initial cohort, artifact, configuration, stop conditions, original-operation lookup and rehearsed behavior or data recovery. |
| Review and evidence | Non-author primary reviewer on formal work. Applicable prior review, TLC, chart review and counterexample replay. Use real environment or UI entries as applicable. Retain originals, access permissions, gaps and later consumers. Record owners, prior values and restoration criteria for temporary resources. |

## Adoption checks

1. Complete one small task through the existing command in isolation, then try one missing prerequisite or out-of-scope action. Observe actual completion and rejection. The [documentation anchor example](examples/local-doc-anchor.md) is one option.
2. For automated dispatch, run the [three-notification exercise](examples/dispatch-checks.md). With manual control only, name the person and tool limits and hold unverified automation. Skill text alone cannot block a model invocation.
3. Close the original session. Have another executor with the same authority resume a task with an unresolved operation, checking the version, usage, original operation ID and next action. Use the [upgrade example](examples/upgrade-checks.md) when diagnosing metrics or protection scope.

## Architecture and periodic review

<Current data and interface owners, architecture decisions and consequences of failure. Cite the checks for those constraints, approved project gates and milestone security scan in the [periodic checklist](../../references/standard/4-periodic-review.md#41-scheduled-checks). Merge duplicate notifications. Trace a separate recurrence to a prevention task. Specify native replacement, repeated live checks and approval for retiring temporary measures.>

## Exceptions

| Clause and reason | Scope, risk and replacement protection | Requirements-owner approval, expiry and revocation | Verification in effect |
| --- | --- | --- | --- |
| <project exception> | <exact difference> | <record or pending> | <actual check result> |
