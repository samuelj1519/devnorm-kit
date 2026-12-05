# 1. Development principles

Start with the user’s task. Distinguish product goals, applicable safeguards and optimization metrics. People decide commitments and authority, models explore and implement within scope, and the harness controls real calls and records observations. Choose the next action by the uncertainty it resolves, the consequences of failure and the cost of attention, execution and maintenance.

## 1.1 Requirements and scope

### 1.1.1 Design for current needs

Start with a real task, who encounters friction and where. Observe a recent example. Without a user, state the assumption that needs testing. For a known defect, start with a reproducible example.

Deliver a one-off service, a reusable capability or a maintained product. Try the least costly way to finish this job, then check what another job can reuse. Honor existing compatibility, testing, build and data commitments.

### 1.1.2 Task boundaries and independent review

The owner sets the intended outcome and acceptable consequences. The executor chooses the implementation. When the goal, impact or feasibility is open, identify an observation that would change the decision and investigate within authorization. Formal candidates receive [non-author review](3-workflow/3.6-independent-review.md). Ground critical expectations in an existing contract, a user sample or an independent observation.

## 1.2 Code design and maintainability

### 1.2.1 Responsibilities and dependency rules

Separate lasting responsibilities: who owns a business fact, who derives an output, and who may apply it externally. Identify real callers and writers. Exercise representative inputs and existing callers before changing contracts, formats, permissions or shared dependencies. Check agreed dependency rules with a real violation.

### 1.2.2 Interfaces and information hiding

Give users and models an entry they can run and an outcome they can inspect. For consequential actions, separate preview, execution and query as needed. Preview recipients and attachments before sending through an authorized tool. Justify new public interfaces, services and dependencies by a known change worth maintaining.

### 1.2.3 State modeling and input parsing

Parse configuration, files, requests and model outputs at their boundaries. Represent what may happen next explicitly: a submitted request with a lost reply has an unknown outcome. For a new state, check callers, data migration, recovery and prohibited effects. Model consequential ordering, concurrency or persisted state under section 3.2.1.

### 1.2.4 Complexity and shared state

Start with one executor for an end-to-end task. Parallelize independent hypotheses or implementations with clear interfaces and writers. Isolate worktrees, databases, queues and external accounts. Use a single writer, mutual exclusion or atomic operations where sharing is necessary.

Keep each rule where it governs all callers. Remove pass-through layers and comments that repeat the code. Preserve clear names, rationale, limits and contracts.

### 1.2.5 Errors and recovery

Before an interruptible action, retain its target, inputs, operation identity and available query. On timeout query the original. Retry within authority only when nonexecution is confirmed or the same key, scope and validity window guarantee idempotency. Stopping sends or restoring code cannot recall a delivered message; address the effect separately.

## 1.3 Testing and acceptance

### 1.3.1 Behavior tests and defect detection

Before implementing, identify the critical behavior, observation point and fault that must fail. Use real input, an external contract or a reference example for the expected result. For an export, open the file and compare its complete set of IDs with the source. Retain the original failure, repair and replay. Prove critical protection with a runnable fault that fails the intended assertion and a correct version that passes.

### 1.3.2 Evidence and test protection

Retain commands, exit codes and raw logs. For UI behavior, include corresponding interactions and screenshots. Record the applicable quick check, formal independent review, actual acceptance and pre-merge full check at their respective stages.

Explain every test change. On a simple task that only adds effective assertions and preserves existing protection, the author reviews the change and runs the registered test-diff check. For changes to existing expectations, skipped tests or relaxed rules or thresholds, follow [implementation](3-workflow/3.5-implementation.md) and section 1.5.2. Pause actions that depend on missing required evidence.

At adoption, register a test-diff check for the project toolchain. Run the machine check and applicable human review. Record an unavailable required check as unrun.

### 1.3.3 Root causes and related defects

Trace the failing entry to the earliest wrong effect and check other callers that rely on the same guarantee. Choose an observation that distinguishes the competing explanations, then run the least costly effective experiment. Compare performance and cost on the actual workload, environment and correct results. Recheck the shared premise of repeated failed repairs. Further tests need a specific missing behavior or plausible undetected fault.

## 1.4 Documentation and standard maintenance

### 1.4.1 Documents and information structure

Keep decisions, independent expectations and [evidence links](3-workflow/evidence-retention.md) on the original task. At handoff, add changes, outstanding operation IDs and available budget. Run a handoff drill only when testing that mechanism.

### 1.4.2 Prevention and automated checks

Automate prevention for a repeatable, detectable error with a known cost. Checks report facts; the applicable rule determines the blocked action. Projects using automatic dispatch also verify deduplication, budget admission and stopping in the [harness](2-project-setup.md). Replay the original failure before trying a changed rule on fresh work.

## 1.5 Automated check schedule

| Trigger | Required checks | Responsibility and failure handling |
| --- | --- | --- |
| While editing | Check authorization and forbidden actions before writes. Format and run fast code checks after edits, returning errors to the agent. | The project tooling owner configures checks. Implementers follow them. Block forbidden actions. Return code failures to section 3.5 and permission gaps to an authorized user. |
| Before commit | Format, code rules, spelling, and reasons for new exemptions, targeting feedback within seconds. | Git hooks run the project's registered quick command. A failure prevents commit and returns to section 3.5. Passing does not authorize a commit. |
| Before merge | Run trusted full checks on the exact combination under [integration](3-workflow/integration.md). | A trusted check service or merge tool runs the project's registered full command. |
| At each milestone or agreed interval | Registered architecture and quality checks, plus diagnostics needed for the current decision. | Record the observation and metric role. Dispatch on a concrete behavior gap or bounded authorization. Failed gates still hold. |

Configure these commands or verified equivalents when adopting the standard, and prove they work. Before writes, check scope, protected files, and forbidden directories. Run commit hooks normally. Push only with authorization.

Run checks for the affected scope on a task branch. Before updating an integration target, run [trusted full checks](3-workflow/integration.md). For rechecks, use [evidence retention](3-workflow/evidence-retention.md) to establish whether an existing result still applies.

### 1.5.1 Selecting checks

Prefer an existing code rule, then a diff or regular-expression scan, then dependency rules or architecture tests. Reserve documented manual review for decisions that cannot be checked automatically. Scanners need positive, negative, and bypass cases. A keyword match does not prove complete coverage.

Required automated checks for forbidden actions, dependencies, full validation, and security cannot become manual approvals because tools are missing. Mark missing or unrun checks `not_run` and stop the affected operation. Follow the [new-check workflow](4-periodic-review.md#42-prevention-and-automated-checks) for review findings.

Errors identify the violated requirement, file or actual value, repair, recheck command, and raw log. For example: business rules import UI types; use business types and convert at the UI boundary, then rerun the dependency check. Reporting only an architecture error is insufficient.

### 1.5.2 Limits and exceptions

Record existing violations individually in the baseline and resolve them over time. Compare individual violations. Keep new violations out of the old baseline, even when swapping them would leave the total unchanged. Raising complexity limits, disabling rules, widening exclusions, lowering severity, or adding skip conditions reduces protection.

Before a reduction, provide the exact change, reason, replacement protection, counterevidence, recovery, and current architecture decision. Obtain a verifiable requirements-owner approval. An author's self-written approval is insufficient. The designated tooling owner implements the approved change, then runs trusted full checks and independent review.

If a specification change requires an old assertion to change, the author stops. The requirements owner assigns a separate task to a test or tooling owner. Keep the assertion until approved. Every approval applies only to its recorded scope.

## 1.6 Suggested tools

Choose tools for actual project needs. Verify versions and options, prove rejection with an incorrect example, then configure them.

| Purpose | Tools or capabilities |
| --- | --- |
| Dependencies | Go: `depguard`, `go-arch-lint`, `arch-go`. Rust: crate responsibilities, Cargo declarations, `cargo-deny`. TypeScript: `dependency-cruiser`, `eslint-plugin-boundaries`. |
| Unused code and dependencies | `unused`, `unparam`, `cargo-machete`, `knip`, Rust `dead_code`. |
| Types and branches | Rust exhaustive `match` and Clippy. TypeScript strict types, exhaustive `switch`, input parsing. Verify tools such as `exhaustive`. |
| Complexity and duplication | `gocognit`, `cyclop`, `funlen`, `nestif`, Clippy, ESLint `complexity`, `max-depth`, `max-lines-per-function`, `jscpd`. |
| Error handling | `errcheck`, `wrapcheck`, Clippy `unwrap_used` and `expect_used`, TypeScript `no-floating-promises` and `no-empty`. |
| Mutation testing | `cargo-mutants`, Stryker, `gremlins`. |
| Exemption reasons | `nolintlint`, Clippy `allow` reasons, `ban-ts-comment`. |
| Automatic triggers | Claude Code `PreToolUse` and `PostToolUse`, Codex approval rules, Git hooks such as `lefthook`. |

## 1.7 Manual review checklist

Select questions for the fixed candidate and real user journey. Keep the decision in the task record.

1. What shows this is a user obstacle? Would a one-off service, an existing tool or a smaller change suffice?
2. What input distinguishes success from a fault, and where did the independent expectation come from? Replay the original failure and affected supported entries.
3. Who owns data, writes, external effects and recovery? Does the outcome match authority? How can the original operation be queried?
4. Which architecture, compatibility, performance, security, accessibility or test protections does the change affect? Is the evidence sufficient?
5. What was observed for engineering, delivery, task completion and benefit? Which action is held, and what permits it to resume?

## 1.8 Milestone checks

Run full checks for the milestone version, including registered gates and required project checks. Verify architectural commitments under the [periodic checklist](4-periodic-review.md#41-scheduled-checks). Use dependency, mutation, duplication, complexity, documentation, exemption or defect records when relevant. Before adding a check, identify the consequence the existing evidence misses.

Keep incomplete checks pending. Repair confirmed issues within their scope and recheck them. Record the evidence and blocked action for unresolved observations.

At adoption, agree on a mutation survival threshold for key modules and obtain dependency approval for the tool. The survival rate is the share of mutants that tests miss. Record a threshold breach in the original task. Within an authorized investigation, identify which supported behavior a surviving mutant would change. For a missed fault, add a behavior assertion and verify that the original passes and the mutant fails that assertion. Record the evidence for equivalent behavior and leave unexplained cases pending. The current gate applies. Relaxing the threshold requires requirements-owner approval. Use [harness admission](2-project-setup.md#23-tooling-and-environment) to deduplicate automatic investigations and enforce the shared budget.

## 1.9 Sources and applicability

Sources include vendor documentation, team experience, and research publications. External links have not all been individually verified. Verify tool capabilities and effects in the project. See [source metadata](../provenance.md).

| Source | Material type | Link |
| --- | --- | --- |
| OpenAI Ryan Lopopolo: Harness engineering | Team experience | [Source](https://openai.com/index/harness-engineering/) |
| Claude Code best practices | Vendor documentation | [Source](https://code.claude.com/docs/en/best-practices) |
| Anthropic: Effective harnesses for long-running agents | Team experiment | [Source](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) |
| Anthropic: Context engineering | Vendor experience | [Source](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |
| Anthropic: Building effective agents | Vendor methods | [Source](https://www.anthropic.com/engineering/building-effective-agents) |
| Codex AGENTS.md guidance | Vendor documentation | [Source](https://developers.openai.com/codex/guides/agents-md) |
| Cursor Lee Robinson: Agent best practices | Vendor experience | [Source](https://cursor.com/blog/agent-best-practices) |
| xAI Lingxi Li: Engineering guide | Individual engineering experience | [Source](https://x.ai/bot/guides/grok-bot-for-engineering) |
| Simon Willison: Vibe engineering | Individual opinion | [Source](https://simonwillison.net/2025/Oct/7/vibe-engineering/) |
| Google code review standard | Review standard | [Source](https://google.github.io/eng-practices/review/reviewer/standard.html) |
| Google: Behavior testing | Testing practice | [Source](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html) |
| Software Engineering at Google, chapter 11 | Engineering book | [Source](https://abseil.io/resources/swe-book/html/ch11.html) |
| Fowler: YAGNI | Design principle | [Source](https://martinfowler.com/bliki/Yagni.html) |
| Thoughtworks: Architectural fitness functions | Architecture evolution | [Source](https://www.thoughtworks.com/en-us/radar/techniques/architectural-fitness-function) |
| Clean Architecture dependency rule | Dependency rule | [Source](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) |
| Ousterhout book excerpts | Book excerpts; full book not read | [Source](https://web.stanford.edu/~ouster/cgi-bin/book.php) |
| Parnas 1972 | Research paper; full paper not read | [Source](https://doi.org/10.1145/361598.361623) |
| Minsky: Type design | Type design practice | [Source](https://blog.janestreet.com/effective-ml-revisited/) |
| Alexis King: Parse at boundaries | Parsing practice | [Source](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) |
| Stripe: Idempotent APIs | Interface practice | [Source](https://stripe.com/blog/idempotency) |
| Internal principles | Internal methods | Local reference material |
