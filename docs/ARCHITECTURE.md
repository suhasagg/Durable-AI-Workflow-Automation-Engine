# Architecture

## Why Temporal
Durability belongs below the LLM. Workflow state, timers, retries, signals and crash recovery are deterministic infrastructure concerns.

## Determinism boundary
Temporal Workflow code contains orchestration only. Model calls, HTTP, database operations and nondeterministic external effects execute as Activities.

## AI planning
The planner returns typed structured output. The workflow only accepts an allowlisted action vocabulary.

## Human approval
Approval is a durable Temporal signal. A process restart does not lose an outstanding approval.

## Idempotency
Every external action receives `workflow-id + step-id` as an idempotency key. Activity retry therefore does not duplicate business effects.

## Compensation
Completed actions are tracked. On a later failure, compensations execute in reverse order. Real integrations need action-specific compensation semantics.

## Scale
Workers scale horizontally by task queue. Separate queues by workload class, tenant, latency or privilege boundary.
