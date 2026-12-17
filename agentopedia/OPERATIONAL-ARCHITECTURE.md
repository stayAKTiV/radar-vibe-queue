# Operational Agentopedia architecture

Agentopedia now exposes a dependency-free Python pipeline behind Frontier Router. The public API is in `agentopedia/runtime/`.

## Pipeline

`classify_task` produces deterministic primary and secondary domains, task type, complexity, competencies, deliverables, risk, research need, and execution intent. `discover_specialists` ranks registry profiles by occupation-family and competency matches, with deterministic tie-breaking and explainable reasons. `resolve_capabilities` resolves real skill paths and tool IDs, reports missing records, and never treats a registry entry as proof that a runtime is connected. `permission_gate` separates read-only, external-read, reversible modification, and consequential modification decisions, returning requested, granted, and denied scopes independently. `RoutePipeline.route` combines these results into a structured plan and report.

## Execution boundary

Registered profiles are not instantiated agents. Execution requires an explicit object implementing the `ExecutionAdapter` interface with runtime discovery and submission behavior. The default `UnavailableExecutionAdapter` returns `execution_unavailable` and never fabricates a runtime, agent, artifact, or parallel status. A future adapter may connect configured subagents, MCP tools, or another runtime after independently checking availability and authorization.

## Lifecycle status

Skill and tool records use `active`, `planned`, `external`, `utility`, or `deprecated`. Active skills must point to an existing package. Planned skills are discoverable metadata only and must not be submitted for execution. External and utility records still require runtime checks.

## Operational states

Reports use `planned`, `awaiting_authorization`, `execution_unavailable`, `completed`, and related states. A plan is never reported as completed. Verification is `not_run` until an adapter returns an execution result; only an explicit completed result with artifacts can produce a passed verification state.

## Example

```python
from agentopedia.runtime import RoutePipeline

report = RoutePipeline().route("Audit my Cloudflare application")
```

The result includes classification, ranked candidates, selected team, resolved capabilities, permission status, execution plan, execution status, and verification status. No external action occurs unless a caller supplies an execution adapter and separately satisfies the permission gate.
