# State modeling

After implementation or state-contract changes, apply [model maintenance](references/maintenance.md) to correspondence, properties, and counterexamples.

## Scope and inputs

Use for state transitions, concurrency, retries, transactions, recovery, or other modeling required by the standard. Express requirements as decidable invariants. Identify actors, shared objects, commit points, failures, and interruption scope. Resolve critical semantics in design first.

## Environment and limits

First check the [evidence reuse criteria](../../standard/3-workflow/3.2-requirements-and-design.md#when-to-reuse-model-evidence) and the current implementation mapping. Only for a new run, set existing `JAVA` and `TLA2TOOLS` and check them with `--check-environment` on the [controlled entry](scripts/statechart). Hold actions requiring that run if tools are missing. Do not download tools automatically. The entry needs POSIX sh and Node with native TypeScript support or Bun. Keep Mermaid if Pele is unavailable under the [rendering guidance](references/render.md).

## Procedure

1. Write TLA+, configuration, and view in an authorized isolated directory. Define finite constants, state boundaries, invariants, and applicable temporal properties. List concrete actions in `Next`. Use terminal-only self-loops for valid termination without masking nonterminal deadlock.
2. Define reader-facing states with `state(vars)` and actions with `step(action, from, to)`. Arrays represent parent states and objects represent parallel regions. Names describe domain behavior and mapping functions use only their arguments.
3. Run the controlled entry. The fixed [main script](../../upstream/cursor-plugins/statechart/scripts/statechart), [dynamic worker](../../upstream/cursor-plugins/statechart/scripts/worker.ts), and dependencies form the packaged runtime. Replace example paths with actual ones:

```sh example
JAVA=/existing/java TLA2TOOLS=/existing/tla2tools.jar sh /copied/devnorm/references/methods/statechart/scripts/statechart SPEC.tla --config SPEC.cfg --view view.mjs --out /isolated/new-result
```

4. Read raw TLC output and reports. Distinguish property violation, deadlock, state limits, unchecked properties, and tool failure. State bounds, constraints, VIEW, and SYMMETRY affect coverage. Explain merged/omitted states and steps.
5. Keep charts readable while preserving every counterexample path and distinct failed property. A merged state with only some failing underlying states may fail; hidden paths are not proven safe.
6. Keep each counterexample and the original failure. Replay critical counterexamples in order at the new candidate's actual entry. If implementation behaves differently, verify the state mapping and apply the [model evidence reuse criteria](../../standard/3-workflow/3.2-requirements-and-design.md#when-to-reuse-model-evidence).
7. Deliver model, config, view, chart, logs, commands, and input hashes. Record every property, result, unrun reason, and excluded scope. The behavior owner reviews the chart.

## Completion and stopping

Applicable properties require a current run or valid reusable originals. Retain counterexamples, chart, mapping and reproduction details. Hold dependent work if tools, authority or evidence for a required fresh run are missing. Replay critical counterexamples on the new candidate at the actual entry and verify the artifact in its target environment.

## Source and adaptation

Uses pinned pstack statechart scripts and reporting, including all non-test runtime dependencies and the dynamic worker. DevNorm adds environment validation to avoid automatic installation. Workflow and completion follow the standard without fixed host models or delegate counts.
