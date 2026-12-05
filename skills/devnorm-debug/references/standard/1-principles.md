# 1. Development principles

Protect correctness and safety and meet agreed performance requirements. Within those constraints, choose an approach that is easy to understand, verify and change. Count communication, tools, rework and maintenance in its cost. Automate requirements that tools can check.

Identify the outcome a user or caller needs in context. Distinguish hard constraints, acceptance criteria and optimization goals. When goals conflict, compare the costs of narrowing scope, delivering in stages, choosing an alternative and changing a commitment. The authorized owner decides changes to commitments. Apply section 1.2 to choose the simplest viable design. If maintenance cost is unclear, compare the changes required for one plausible follow-up.

Use the [development workflow](3-development-workflow.md) and the [check schedule](#15-automated-check-schedule).

## 1.1 Requirements and scope

### 1.1.1 Design for current needs

State the goal and exclusions in the task brief. Add configuration, extension points, and dependencies only for demonstrated needs. Reading JSON does not require a plugin framework. Use tools to find unused code and dependencies.

Refactoring, tests, and build checks are maintenance work. The absence of a new feature does not justify removing them. Dependency additions and deletion of non-build files still require authorization.

### 1.1.2 Task boundaries and independent review

Give each task a goal and acceptance outcome. Plan large changes first. For a [formal task](3-workflow/3.1-task-classification.md), a non-author primary reviewer checks the complete behavior and evidence. Follow [independent review](3-workflow/3.6-independent-review.md) for the initial review, rechecks and blockers.

## 1.2 Code design and maintainability

### 1.2.1 Responsibilities and dependency rules

Document each module's responsibility, allowed dependencies, and forbidden dependencies. For example, business rules must not depend directly on UI or transport frameworks, and UI code must not write the database directly. Check dependencies automatically before development and merge. Compare the architecture description with actual code periodically.

Prove the dependency check rejects a real violation when adopting it.

### 1.2.2 Interfaces and information hiding

Expose only the contracts callers need. Review interfaces that leak database or framework types, require a hidden operation order, or create chains of forwarding modules.

Do not wrap a single SQLite implementation in a matching set of interfaces for a hypothetical database replacement. A single implementation or caller is a review clue, not a reason to remove a necessary interface or test boundary.

### 1.2.3 State modeling and input parsing

Parse external configuration, files, requests, and model output into explicit types before business logic. Represent mutually exclusive states with types. Avoid contradictory combinations of booleans and optional fields. Check every branch when adding an enum variant.

Before the main logic, define core data types, reads, writes, and state transitions, then choose data structures. Reuse suitable project types. Test the design with representative inputs without designing every detail in advance.

For example, do not freely combine `connected`, `sessionID`, and `disconnectedAt` into connection state. Internal calls need not repeat boundary validation. Verify the actual guarantees of types, exhaustive branches, and parsing tools in the project.

### 1.2.4 Complexity and shared state

Use clear names and signatures. Make data sources and writers traceable. Keep each rule in one place, remove useless forwarding, and control nesting, complexity, and duplication.

A chain such as `handler → service → manager → helper` adds reading cost when every step only forwards. Set size and complexity limits from project evidence and tighten them gradually.

When several actors may write shared state, first separate their write targets. Use a single writer, mutual exclusion, or atomic operations only where sharing is necessary. A verbal convention is not concurrency control.

Keep comments that explain design decisions, external limits, and public contracts. Remove comments that repeat code. Implement and verify structural protection before deleting a duplicate written constraint.

### 1.2.5 Errors and recovery

Handle errors explicitly. Empty `catch` blocks and defaults must not hide failures. For writes, sends, and other side effects, define and test partial failure, crashes, and repeated execution.

Verify end-to-end idempotency before retrying. Query the original operation when its result is unknown. Legitimate failures need an explicit rejection or recovery path.

## 1.3 Testing and acceptance

### 1.3.1 Behavior tests and defect detection

Derive assertions about results and side effects from the key behaviors in the design. They must detect incorrect behavior and allow internal changes that preserve it. Copying the algorithm or only counting internal calls cannot establish the expected business outcome.

Keep evidence of the original failure and successful repair. Verify critical protection against a runnable incorrect version. A compilation failure is not proof that a behavior check detected the defect. Use mutation testing at milestones where applicable.

### 1.3.2 Evidence and test protection

Retain commands, exit codes and raw logs. For UI behavior, include corresponding interactions and screenshots. Record the applicable quick check, formal independent review, actual acceptance and pre-merge full check at their respective stages.

Explain every test change. On a simple task that only adds effective assertions and preserves existing protection, the author reviews the change and runs the registered test-diff check. For changes to existing expectations, skipped tests or relaxed rules or thresholds, follow [implementation](3-workflow/3.5-implementation.md) and section 1.5.2. Pause actions that depend on missing required evidence.

At adoption, register a test-diff check for the project toolchain. Run the machine check and applicable human review. Record an unavailable required check as unrun.

### 1.3.3 Root causes and related defects

Before reproducing a defect, identify what the user needs to finish, through which entry point, and how to observe completion. If the failure affects their next action, include that action in acceptance. Trace how the error causes the user's task to fail and check which other entries rely on the same guarantee. Fix it within the existing responsibility when that is sufficient.

Measure existing bottlenecks, performance and cost benefits on the actual subject and record the numbers and method. For a new capability, specify load, environment and target, and test assumptions that determine feasibility. Reproduce a defect, find the first wrong behavior and check related paths. Explain how any added null check, retry or default addresses the cause and protects legitimate failure states.

Include recurring defects in periodic review and automate their detection where possible.

After two substantive repairs based on the same premise fail, state the premise and test it in a minimal experiment. Continue under the original rework budget. See [task-specific methods](3-workflow/3.5-implementation.md#351-task-specific-methods).

## 1.4 Documentation and standard maintenance

### 1.4.1 Documents and information structure

Keep current plans, architecture decisions, and constraints in the repository. Chat alone is insufficient. Entry documents provide common commands, constraints not apparent from code, and links to details. Keep the full standard out of `AGENTS.md`. Review links and stale content periodically.

### 1.4.2 Prevention and automated checks

Register findings and prevent recurrence under [prevention and automated checks](4-periodic-review.md#42-prevention-and-automated-checks). Follow section 1.5.1 for selecting checks and writing error messages.

Reviewers focus on design and correctness. Tools handle style. Repair false positives as well. The requirements owner must approve any reduction in existing protection.

## 1.5 Automated check schedule

| Trigger | Required checks | Responsibility and failure handling |
| --- | --- | --- |
| While editing | Check authorization and forbidden actions before writes. Format and run fast code checks after edits, returning errors to the agent. | The project tooling owner configures checks. Implementers follow them. Block forbidden actions. Return code failures to section 3.5 and permission gaps to an authorized user. |
| Before commit | Format, code rules, spelling, and reasons for new exemptions, targeting feedback within seconds. | Git hooks run the project's registered quick command. A failure prevents commit and returns to section 3.5. Passing does not authorize a commit. |
| Before merge | Run trusted full checks on the exact combination under [integration](3-workflow/integration.md). | A trusted check service or merge tool runs the project's registered full command. |
| At each milestone or agreed interval | The project's 3–5 architecture health checks, mutation testing, duplication, complexity, documentation, and quality data. | The assigned owner runs checks. Repair findings through the workflow, then recheck. Do not bypass the main workflow for repairs. |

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

For formal work, the reviewer selects the questions relevant to the behavior and impact. Record the conclusion, blockers, required but unverified items and evidence in the original task record. Apply [independent review](3-workflow/3.6-independent-review.md#approval-and-blockers) to decide approval. Style suggestions are optional. Resolve failed mandatory checks.

1. The change serves the current requirement without hypothetical features.
2. Interfaces are clear and hide implementation details from callers.
3. Types exclude contradictory states and external inputs are parsed.
4. Names, data sources, and writers are clear.
5. Error handling is explicit and failures are not hidden by defaults or empty handlers.
6. Tests cover side-effect retries and recovery. Unknown results are queried first.
7. Tests detect incorrect behavior. Critical incorrect versions can run.
8. Actual commands, exit codes, raw output, and applicable UI evidence exist.
9. Each test change has a rationale and its existing protection has been checked. Changes to existing expectations or weaker guarantees have the required approval and review.
10. Defects have reproduction, root-cause analysis, and related-path checks.
11. Current decisions are documented and superseded decisions no longer guide execution.
12. Checkable defects have automation tasks. Other findings have specific reasons why automation is unsuitable.

## 1.8 Milestone checks

Run full checks for the milestone version. Use the [periodic checklist](4-periodic-review.md#41-scheduled-checks) in the project execution contract to check dependencies, mutation tests, duplication and complexity, stale docs, exemptions and recurring defects. Summarize rework, review finding count, post-merge regressions and growth in duplicated code. Register 3–5 architecture checks, their baselines and measurement rules in the same checklist.

Keep unrun checks pending and unknown data unknown. Repair and recheck ordinary low-risk findings directly. Use a task brief and the main workflow for other findings.

At adoption, agree on a mutation survival threshold for key modules and obtain the required dependency approval for the tool. Survival rate is the share of mutants that tests do not detect. If the rate exceeds the threshold, open a task to add tests. Relaxing the threshold requires requirements-owner approval.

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
