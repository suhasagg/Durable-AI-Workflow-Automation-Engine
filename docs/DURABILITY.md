# Durability model

Temporal persists workflow event history. If a worker dies, another worker replays history and reconstructs workflow state.

Use:
- Activities for model/API calls
- retry policies for transient failures
- heartbeats for long activities
- signals for external events and approvals
- queries for current state
- timers instead of process sleeps
- Continue-As-New for very long histories
- versioning for workflow-code evolution

Never put current time, random calls, direct HTTP or ordinary database I/O inside Workflow code unless using Temporal-safe primitives.
