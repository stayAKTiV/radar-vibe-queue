# Agent profile template

Copy into `agentopedia/AGENT-REGISTRY.json` (or the data module that generates it) and fill every field.
A profile is a definition, not a deployed agent, and never a permission grant.

```yaml
id: agent.example-specialist          # ^agent\.[a-z0-9-]+$
name: Example Specialist
occupation_family: software-fullstack # must exist in ONTOLOGY.md
occupation: example specialist
specialization: bounded specialty
mission: one measurable sentence
status: profile
triggers: [phrase a user would actually type]
responsibilities: [what this role owns]
knowledge: [what it must know — not what it may do]
core_skills: [skill.<id> from SKILL-REGISTRY.json]
supporting_skills: [skill.<id>]
reasoning_requirements: [how it must reason]
tool_requirements:
  - {tool: tool.filesystem, capability: read, required: true}
api_mcp_requirements:
  - {name: "named service", kind: api, optional: true}
runtime_requirements: [what the runtime must provide]
memory_requirements: [what it must be able to recall]
execution_procedure: [step, step, step]
evaluation_criteria: [a check someone could actually run]
security_boundaries: [what it must never do]
permission_requirements:
  - {scope: read, target: "named project context", approval: runtime}
escalation_and_handoff: [when to stop, what to hand over]
source_ids: [source.<id>]
```

## Rules

- `knowledge`, `core_skills`, `execution_procedure` and `permission_requirements` are four different fields. Never merge them.
- Every `tool_requirements` entry must name a tool in `TOOL-REGISTRY.json` and a capability that tool declares.
- Every `permission_requirements.target` must be specific. Wildcards are rejected by the validator.
- Every `evaluation_criteria` entry must be checkable by a third party.
- `source_ids` must exist in `SOURCE-REGISTRY.json`.
