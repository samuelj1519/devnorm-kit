# 2. Project setup

On adoption or a change of version or execution environment, use one real task to exercise the run, observation and handoff paths. For routine work, read only the agreements needed for the next action.

## 2.1 Standard version and project rules

Link the [standard](README.md) and [adoption record](../../assets/templates/project-adoption.md) from the project entry. Pin the adopted version and package digest or source commit. Identify the owner, real entry point, authorized environment and active mandatory checks. Project policy owns product facts and authority. Each task records its differences.

On upgrade, trace the branch rules, commit hooks and CI to find which check holds which action. Projects may tighten rules. Reducing a safeguard needs requirements-owner approval of the scope, risk, replacement protection, expiry and revocation. Keep the current gate until its approved replacement is active and verified.

## 2.2 Plans and architecture decisions

Choose a one-off service, reusable capability or maintained product. A temporary script can be retired after delivery. Retain data, permissions and delivery evidence under their respective agreements. For a lasting capability identify its users, maintainer, interface and exit path.

Respect approved product commitments, trust boundaries, data writers, and migration and recovery owners. When a prototype or actual use changes one of these decisions, the authorized owner settles the new contract. Update the [architecture decision](../../assets/templates/architecture-decision.md) and affected plans, tasks and checks. The implementer can choose reversible details within authority.

## 2.3 Tooling and environment

Provide an existing run command, an independent sample and an entry that exposes the actual outcome. People decide value and acceptable external effects. Agents experiment within authority. The execution environment (harness) enforces data, target, action and spending limits. Authorize previews, production writes and external sends separately. Record local or remote delivery, effective destination, refs and authority under [version control](6-version-control.md).

Check existing work and writers. For parallel work isolate databases, accounts, queues and external writes too. Assign one writer where isolation is unavailable. For faulty-version probes, use physically separate copies of source, test data and build outputs. Exclude nested directories, aliases and hard-linked test artifacts. Verify the executable used. Serialize shared input under section 3.4.

<!-- devnorm:condition:bounded-dispatch:start -->
**Automatic dispatch.** Enforce the following before invoking a model. Apply the same decisions manually for human-run work. Where a controller is missing or an entry bypasses it, record the gap and have a person decide whether to start. Loading a skill alone cannot enforce a stop.

1. Declare each metric's purpose and scope. A diagnostic can prompt an investigation within the existing allowance. A failed gate blocks its designated stage. Before admitting metric optimization, the owner identifies the commitment or task it serves, scope, limit and stop condition. Hold that optimization when [actual outcomes diverge](3-workflow/3.3-task-planning.md#metrics-and-automatic-dispatch); keep registered gates in force.
2. Identify a blocker by project, original task, behavior or rule, and target. Retain the evidence, action authority and its verifiable unique ID, budget and investigation status. Replayed facts or approvals refer to their existing disposition. Hold the action on a missing approval ID or a conflict with its registered scope. A new ticket, session or commit alone adds no evidence. Check applicability when the candidate changes.
3. Reassess on new evidence or a new bounded assignment from the owner. An assignment may use existing funds. Credit only an explicit budget increase; funding alone grants no action authority. Atomically check authority, claim the action and reserve its known upper bound before execution. Workers, children and retries share the budget. Launch at most once for the same basis and action. If capacity is unknown or insufficient, record the pending work. Authorized reads outside that allowance may continue.
4. Close supplemental testing once the difference is explained and no behavior gap remains. Preserve the gate decision. If evidence or an explanation is missing at the limit, end the attempt and pause the investigation with its gap and owner. Duplicate notices start no calls in either state. For an unknown result retain the reservation, query the original operation and settle verified use. Check authority, idempotency and potential cost before retrying.

On adoption or a change of runtime, use the [dispatch exercise](../../assets/templates/examples/dispatch-checks.md) and inspect counts at the actual invocation boundary. Mandatory automated checks still run through their registered tools.
<!-- devnorm:condition:bounded-dispatch:end -->

## 2.4 Task records and evidence

Use the original task record for the goal, independent criteria, authority and applicable candidate. Use the minimum permitted redacted sample. Retain commands, inputs, exit codes and observation locations within data permissions. Cite originals under [evidence reuse](3-workflow/evidence-retention.md). On interruption or transfer, add open operation IDs, available budget and the next owner. The successor checks what changed.
