# <Project> architecture

Explain enduring boundaries with real tasks. For a one-off service retain the entry, data and delivery evidence that will still be needed. Before inviting reuse, define interfaces, maintenance ownership and exit.

## Responsibilities and dependencies

| User or old-client entry | Owner of data and decisions | Permitted module or service | Forbidden dependency, permission or extra write |
| --- | --- | --- | --- |
| <path and caller> | <single writer and interface> | <dependency and purpose> | <commitment at risk> |

## Current decisions and invariants

<Reference approved [architecture decisions](architecture-decision.md) and versions. Which actions can be previewed, executed, queried, reversed or compensated? If the external system offers no query or idempotency, who owns unknown outcomes? Separate concurrent writes when possible. Specify synchronization and recovery for shared state.>

<a id="three-to-five-architecture-health-checks"></a>

## Architecture risks and verification

| Commitment at risk and affected user | Baseline, gate or diagnostic use | Actual entry, valid and violating samples | Decision and owner |
| --- | --- | --- | --- |
| <existing clients must read new records before upgrading> | <supported versions; failure holds release> | <read a candidate record with an old client; verify the same check reports a read failure for an incompatible record> | <hold release if unreadable; the interface owner restores compatibility> |
| <e.g. latency per delivered order> | <comparable load and unit of work> | <real entry, raw output> | <diagnose the change; assign confirmed regressions to the owner> |

## Security scans

<Registered tool, milestone command, scope, version, action held on failure and method for checking false positives. Record missing required tools as unrun. Check installation authority separately.>

## Periodic review and issue tracking

<Interval and owner. Cite the [periodic checklist](../../references/standard/4-periodic-review.md#41-scheduled-checks) and original finding. Replay the failure and valid path for confirmed impact. Assign an owner to unknowns.>

## Limits and automation

<Who maintains the rule, where it runs and what behavior it protects. Identify the affected behavior and measurement that justify a proposed change. Relaxing a limit requires requirements-owner approval, independent review and trusted full checks. Verify automated dispatch under the [execution contract](../../references/standard/2-project-setup.md#23-tooling-and-environment).>
