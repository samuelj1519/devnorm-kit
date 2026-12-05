# Project adoption

Record the adopted version, project differences, and actual check commands under [project setup](../../references/standard/2-project-setup.md).

## AGENTS.md or equivalent entry

Use the approved versions and paths. See [local link repair](examples/local-doc-anchor.md) for a routing example.

```markdown
This project adopts DevNorm version <version>.
Actual standard location: <installed package standard entry or an accessible project path>
Adoption identity: <approved release artifactHash; exact complete commit when adopting source>
Adoption approval: <source, date, exact scope>
Project differences: <path and version>
Execution contract: <table below or existing project rules: resources, checks, trusted origins, isolation, evidence>
If required resources, command mappings, or authorization are missing, stop dependent actions and report the gaps.

At startup read this entry, the task and relevant plan and progress records. Confirm the working location when changing sessions.
On adoption or upgrade, check the standard entry and project differences. Classify under section 3.1. Check simple tasks directly. Follow applicable design, review, implementation and acceptance stages for formal tasks. Use chapter 5 for UI, section 3.4 before input or approval, and chapter 4 for periodic checks.
Commit checked, complete increments within authorization and verify the SHA. Validate the exact target and candidate combination before integration. Use section 3.8 for authorized delivery and its results.
Project rules may add or strengthen requirements. Relaxing a baseline requirement needs explicit requirements-owner approval.
```

On adoption or upgrade, follow the actual integration path. For configured CI and hooks, check target-branch requirements, triggers, commands and thresholds against a recent applicable run or an authorized probe. Record discrepancies and unknowns. The owner retains the gate or authorizes a change; apply the current gate until its replacement is verified. See the [coverage example](examples/upgrade-checks.md) if needed.

## Roles and existing interfaces

<Requirements owner, delegated approvers, coordinator, implementer, independent reviewer, and permissions. Preserve existing tool commands, environment variables, and arguments. Record adapter mappings.>

## Required project information

| Item | Project value |
| --- | --- |
| Product/plan authority | <goal documents, module versions, historical boundary> |
| Prohibitions and authorization | <real data, credentials, network, install, Git operations, exact approvals; no expansion> |
| Roles and skills | <implementation/review/coordination, disabled executors, actual models, quota checks> |
| UI applicability | <Record project-specific requirements and evidence locations under [UI acceptance](../../references/standard/5-interaction-and-interface/5.8-ui-acceptance.md). Use defaults for gaps. Record old and new requirements, risks, replacement safeguards and requirements-owner approval for a reduction.> |
| Standard and method resources | <accessible main entry and every standalone skill, adopted identities, dependencies, and licenses; no sibling skill or maintainer-local path dependency> |
| Verification commands | <Quick, affected and full commands and scope, test-diff protection, applicable real entry points, trusted toolchain and baseline. Record coverage scope, behavioral review of diagnostic differences and registered hard thresholds. Mark missing required evidence pending.> |
| State-model review | <section 3.2.1 applicability, statechart/TLC entry, plan/model records, chart-review owner, implementation counterexamples> |
| Changes affecting production | <For manual or automated changes affecting real users, production data or external systems, identify the release entry, owner, artifact, configuration and authorization. Record initial exposure, sample, window, signals, stop conditions, result lookup, containment or recovery rehearsal, and rechecks of behavior, data and external effects. See [verification and acceptance](../../references/standard/3-workflow/3.7-verification-and-acceptance.md).> |
| Task classification and checks | <criteria for handling simple tasks directly, one formal-task record and non-author primary reviewer, applicable prior review, models and actual acceptance, and approved project trials> |
| Writers | <single owners of shared interfaces, generated content, locks, aggregate state> |
| Git/checkouts | <per the [collaboration standard](../../references/standard/6-version-control.md), record branches and their writers, commit format and language, merge method, actual approval accounts, tag and evidence retention, cleanup and history exceptions. Refer to Verification commands for checks and the next row for targets and authorization. State platform gaps and replacement safeguards> |
| Delivery and authorization | <default local or remote delivery, repository, effective push destination, target refs including the main branch, and responsible role. Record commit and integration authorization, one-time approval or valid [standing push authorization](../../references/standard/6-version-control/6.4-pushes-and-pull-requests.md#push-authorization) with scope, conditions and revocation, and conditions and authorization for version releases> |
| Input mutual exclusion | <acquire/hold/release owners, target, launch batch/time, stop on failure; equivalent replacement needs evidence and exact approval> |
| Isolation | <clean input copy/worktree, fictional samples, test-data/runtime-output directories, trusted execution entry, real app identity, CUA limits; missing environment means not run, not inapplicable> |
| Evidence/status | <existing authoritative task record, accessible original logs and access controls, failure/unrun terms, retention-policy reference; protect active/open/referenced evidence and exclude private material from packages> |
| Temporary resources | <owners and previous values for creating/verifying/releasing processes, locks, worktrees, temporary permissions and configuration; query unknown outcomes, preserve restoration failures, and leave others' or investigated material intact> |
| Alignment | <approved standard version, next reviewer, conflicts/exceptions> |

## Architecture and periodic review

- <Responsibilities, dependency rules, invariants, and current approved decisions>
- <Dependency guard, actionable errors, 3–5 architecture checks with baselines/limits, milestone security scan, tool choice without forced installation>
- <Milestone/interval, review owner, findings, task creation, main-workflow repair, return and recheck>
- <Periodic quality data and sources. Combine duplicate reports of one incident. A separate incident with the same failure mechanism requires checking the existing prevention task or the documented automation limit.>
- <Long-term and temporary requirements, native-equivalent/repeated-live/approval removal conditions>

## Exceptions

| Rule ID | Project condition and reason | Exact difference, risk, replacement protection | Approval, expiry, revocation | Status |
| --- | --- | --- | --- | --- |
| <ID or none> | <reason> | <content> | <source; pending conflicts remain unresolved> | <pending / active / revoked> |

During adoption, test normal tasks and deliberately incorrect versions or out-of-scope tasks. Confirm acceptance and rejection separately.
