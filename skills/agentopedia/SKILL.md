---
name: agentopedia
description: Universal specialist discovery and capability-mapping layer for assembling governed agent teams, loading portable skills, retrieving source-backed knowledge, and evaluating execution without granting permissions.
---

# Agentopedia

Agentopedia is RADAR VIBE QUEUE's structured intelligence layer. It maps a task to the smallest effective specialist team, portable skills, relevant tools, and source-backed knowledge. It is a registry and routing contract—not a deployment of independent agents and not an authority grant.

## Activation

Activate when the user asks to discover specialist skills, assemble an agent team, equip an agent, map tools or knowledge to a task, or continue using the RADAR skill repository. For a simple task, prefer the existing specialist skill and do not create a team.

## Progressive disclosure

1. **Discovery:** read `agentopedia/AGENT-REGISTRY.json`, `SKILL-REGISTRY.json`, and `ROUTING-CONTRACT.md`.
2. **Execution:** load only the selected skill package and agent profile, then inspect required tools and permissions.
3. **Specialist knowledge:** retrieve only the relevant source records and linked documentation. Never load the whole library by default.

## Required routing procedure

1. State the desired outcome, constraints, and evidence standard.
2. Classify disciplines and actions using `ONTOLOGY.md`.
3. Reuse existing RADAR skills before proposing a new package.
4. Select the smallest team: one accountable lead, bounded specialists only where needed.
5. Map each workstream to inputs, outputs, dependencies, acceptance criteria, and handoff evidence.
6. Verify tool availability and authorization independently. A skill, source, or profile never grants permission.
7. Execute through available runtimes; if subagents are unavailable, use the sequential fallback.
8. Evaluate outputs against the profile criteria and report verified evidence, unknowns, and limitations.

## Mandatory separation

- **Knowledge:** source-backed information available to the agent.
- **Competency:** reasoning and judgment the profile requires.
- **Execution:** actions enabled by skills and tools.
- **Authorization:** explicit scope granted by the active environment or user.

Fail closed when target, scope, identity, permissions, or tool arguments are unclear. Do not claim parallel execution, integrations, source access, or deployment unless confirmed.

## Registries and validation

Registries live under `agentopedia/` and use stable IDs. Run:

```bash
python3 scripts/validate_agentopedia.py
```

The validator checks schemas, required fields, unique IDs, references, permission definitions, evaluation criteria, and source URL reachability when `--network` is supplied.
