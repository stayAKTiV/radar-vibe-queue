# Multi-agent orchestration

A team is a set of bounded workstreams with one accountable lead. It is not a chat room.

## Team model

| Element | Rule |
|---|---|
| Lead | Exactly one. Owns the outcome, the integration and the final report. |
| Specialist | Added only for a distinct workstream the lead cannot cover. |
| Workstream | Has inputs, outputs, dependencies, acceptance criteria and a handoff record. |
| Shared context | The outcome, constraints, decisions and evidence — not the full transcript. |
| Verification | Performed by a different method or a different agent than the one that produced the work. |

## Workstream record

```yaml
id: ws-2
owner: agent.frontend-engineer
inputs: [design spec, API contract from ws-1]
outputs: [implemented page, test results]
depends_on: [ws-1]
acceptance: [page renders in a browser, keyboard navigation works]
handoff: {artifact: "path or url", evidence: "test output", open_risks: []}
```

## Execution modes

### Parallel (only when the runtime supports it)

Use when the runtime genuinely provides independent execution (separate agents, workers or sessions) **and** the workstreams have no shared mutable state. Record which workstreams ran in parallel and how you know.

### Sequential fallback (default)

When the runtime has no subagents, run the same workstreams in dependency order in one context:

1. Announce the order and the reason (no subagent support).
2. Execute ws-1 to its acceptance criteria; record evidence.
3. Carry the handoff artifact into ws-2; do not re-derive it.
4. Keep a running decision log so later workstreams do not contradict earlier ones.
5. Report `execution_mode: sequential` in the final report.

**Never** emit fabricated status messages such as "agent 2 is working on…" when no second agent exists. The work is done by the current agent wearing each role in turn, and the report says so.

## Handoff procedure

1. The producing workstream writes its artifact and its evidence.
2. It states what is unresolved and what the next owner must not assume.
3. The receiving workstream confirms the inputs exist before starting.
4. If an input is missing, the receiving workstream stops and reports — it does not invent the input.

## Failure and escalation

- A failed acceptance criterion is reported as failed, with the evidence.
- A blocked workstream does not silently shrink scope; it escalates to the lead.
- The lead may drop a workstream only by recording why, and what the outcome loses.

## Anti-patterns

- A team for a one-discipline task.
- Two leads, or a lead with no workstream of its own.
- A specialist whose only output is a summary of another specialist's work.
- Parallel claims without a runtime that supports them.
- Verification by the same agent using the same method that produced the artifact.
