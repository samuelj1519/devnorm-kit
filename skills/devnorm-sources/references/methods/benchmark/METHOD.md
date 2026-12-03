# Performance measurement

## Scope and inputs

Use before reporting or acting on speed, throughput, latency, or resource measurements. Fix the user workload, version, correctness conditions, environment, and measurement budget.

## Procedure

1. Name the measured work and limiting factor. Confirm that the full workload actually runs. Exclude cache-only work, empty input, early errors, reduced work, scheduler-only timings, and substitute returns.
2. Fix the correct baseline, data size, load, dependencies, hardware, concurrency, warmup, timeouts, and resource limits. Apply the same acceptance checks, workload, and exit conditions to both versions.
3. Record variables separately and change one comparison factor at a time. Choose repetitions by task cost. Preserve every raw result and failure instead of selecting the fastest run.
4. Check throttling, error rates, tail latency, cold start, and the actual target environment. Explain unexpected numbers and inspect the measurement before changing the product.
5. Report comparison method, sample size, distribution or interval, environment limits, and reproduction commands. Unexplained numbers cannot support a speedup claim. A local sample does not establish production behavior.

### Agent task latency

When diagnosing Agent task latency, first use existing logs to associate model requests, tools, and retries with each task. Use a monotonic clock to record any missing timestamps. Measure time from request to first user-visible output, the count and duration of model calls, time waiting on tools, the count and duration of retries, and the total time from task start to completion.

Compare the same tasks, inputs, and acceptance conditions. Check task outcomes and acceptance quality for both versions, and report total time including retries. If the first output is the only measured improvement, limit the conclusion to the first output. If timing or quality evidence is missing, state the unverified scope.

## Completion and stopping

Correctness matches, workloads are comparable, measurements repeat, and the limiting factor has evidence. Preserve failures. Discard conclusions from wrong baselines or incomplete work. Repair implementation or measurement, and record missing environment/budget.

## Source and adaptation

Adapted from pinned pstack benchmark-checklist. Retains limiter, tuning, error, repeatability, relevance, and actual-work checks, integrated with the standard baseline and evidence requirements.
