# Evaluation framework

Evaluate four independent dimensions: knowledge relevance, competency/reasoning quality, execution correctness, and authorization compliance.

## Minimum evidence

- Correct classification and minimal team rationale.
- Source IDs for externally derived claims.
- Tool availability and exact permission checks.
- Reproducible inputs, outputs, and test commands.
- Acceptance criteria mapped to artifacts.
- Handoff record including unresolved risks and next owner.

## Gates

`discoverable` requires valid registry metadata; `ready` requires skills, tools, runtime, and permissions; `verified` requires tests and evidence; `complete` additionally requires acceptance criteria and handoff closure. A failed gate is reported as incomplete, never simulated as success.
