# 2. Project setup

Check this chapter when first adopting the standard, changing its version, or changing tool capabilities. Read relevant material on demand during routine work.

## 2.1 Standard version and project rules

The common standard covers collaboration, authorization, verification and delivery. Project rules specify product facts, commands, responsibilities, environment and cleanup. Task records identify the exact inputs, files, executor, checks and authorization.

Project rules specify user goals, hard constraints, acceptance criteria and default methods. For formal tasks add the current goals, trade-offs and verification method. Compare conflicting goals under chapter 1. Refer changes to existing hard constraints to the authorized owner.

Project rules may add or strengthen requirements. For an exception, record the conflicting clause, reason, exact scope, risks, replacement checks, expiry, and revocation. Obtain requirements-owner approval. One project's permission does not authorize another project. Apply existing exact approvals within their original scope.

Reference the [standard](README.md) from `AGENTS.md` or an equivalent entry. Record the adopted standard version, exact commit, product-plan version, and task input version separately.

## 2.2 Plans and architecture decisions

The current plan identifies goals, scope, interfaces, states, failure and recovery behavior. When a prototype or detailed design changes requirements, update the plan with the confirmed decision and scope before updating tasks, implementation and tests.

Refer changes to approved decisions, product commitments, trust boundaries, write ownership, migration or rollback responsibilities, or authorized resources to the authorized owner. Record key architecture choices in a [decision record](../../assets/templates/architecture-decision.md) approved by the requirements owner. The implementer may make reversible engineering choices within the approved contract and authorization.

Give implementers the current relevant decisions. If a version is missing, the goal is obsolete or decisions conflict, the coordinator presents the differences to the authorized owner. Pause affected actions and continue independent authorized work.

## 2.3 Tooling and environment

Use the [project adoption template](../../assets/templates/project-adoption.md) to confirm actual commands, capabilities, role limits, input mutual exclusion, independent checkouts, and isolation from real environments. Record missing dependencies or permissions and resolve them within authorization.

Before work, check repository path, branch, existing changes, and actual writers. Use independent copies for long implementation, parallel work, and incorrect-version probes. Candidate and incorrect-version source, test data, and build outputs must be physically isolated. They must not share outputs, alias each other, be ancestor directories, or hard-link test artifacts. Verify the actual compiled source and executable.

Follow the [Git collaboration standard](6-version-control.md) for Git operations. At adoption, define the expected delivery target, remotes and main branch, commit format, merge method, checks, owners and authorization, release policy, retention, and cleanup. Record any standing permission separately from the delivery requirement, including its scope and revocation. Tasks inherit these policies and record only their objects, authorization, and differences.

## 2.4 Task records and evidence

Read the task record, project prohibitions and relevant topic records, usually one or two. Read the relevant full plan and approval request. Reference unchanged standards and records. Save long output in an authorized directory and report results, commands, exit codes, blockers and evidence locations.

Use [records and evidence](3-workflow/evidence-retention.md) to plan how to record, retain and reuse evidence.

Use fictional data or approved read-only copies. Do not read credentials. Logs, screenshots, and samples must not contain secrets or unauthorized real data. On a change of executor, update progress, remaining work, evidence, and next owner.

Verify the original session and artifact after a tool notification, then act within existing authorization.
