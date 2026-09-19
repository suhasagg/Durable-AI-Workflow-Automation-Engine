# Security

Production requirements:
- OAuth/OIDC on API
- tenant authorization on workflow start/query/signal
- workload identity for workers
- secret manager, never prompts
- tool/action allowlists
- schema validation
- approval for high-risk actions
- immutable audit logs
- PII redaction
- MCP/tool prompt-injection defenses
- egress policy
- per-tenant rate and cost budgets
- idempotency and replay-safe side effects

An LLM must never approve its own privileged action.
