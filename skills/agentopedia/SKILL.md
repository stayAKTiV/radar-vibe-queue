---
name: agentopedia
description: Universal specialist discovery and capability-mapping layer. Use when a task needs specialist roles identified, a team assembled, an agent equipped with skills and tools, or a task mapped to knowledge sources — and when continuing work in the RADAR skill repository. It maps capability; it never grants permission.
---

# Agentopedia

Agentopedia is RADAR VIBE QUEUE's specialist-discovery layer. It maps a task to the **smallest effective team**, the **skill packages** that team loads, the **tools** it needs, and the **sources** that back its claims.

It is a registry and a routing contract. It is not a deployment of agents, and it is not an authority grant.

## When to activate

Activate when the request is about **who** should do the work or **what capability** is needed:

- "Initiate the Agentopedia skill", "find the appropriate specialist skills for this task"
- "Build me a team of AI developers", "assemble an animation production team"
- "Create a 3D robotics application", "build a mobile application with an AI backend"
- "Research and equip a cybersecurity agent", "create an autonomous office assistant"
- "Audit my Cloudflare application" (needs the Cloudflare audit specialist)
- "Continue using the existing RADAR skill repository"

Do **not** activate for a simple single-discipline task that an existing specialist skill already covers. Route it directly with Frontier Router.

## Progressive disclosure

| Level | Load | When |
|---|---|---|
| 1 — discovery | `agentopedia/AGENT-REGISTRY.json`, `SKILL-REGISTRY.json`, `ROUTING-CONTRACT.md` | always, to classify |
| 2 — execution | the selected `skills/<name>/SKILL.md` and the selected agent profile | only for the chosen team |
| 3 — specialist knowledge | the selected `SOURCE-REGISTRY.json` records and the documents they link | only for the workstream that needs them |

Never load the whole source library. Never load a profile you did not select.

## Routing procedure

1. **State the outcome.** What must exist at the end, for whom, under what constraints, to what evidence standard.
2. **Classify.** Map the request to occupation families and actions using `agentopedia/ONTOLOGY.md`. A workstream that spans two families is two workstreams.
3. **Reuse first.** Check `SKILL-REGISTRY.json` for an existing package before proposing a new one. Existing RADAR skills take precedence.
4. **Select the smallest team.** One accountable lead. Add a specialist only for a distinct, bounded workstream. A one-discipline task gets one profile, not a team.
5. **Map each workstream.** Inputs, outputs, dependencies, acceptance criteria, handoff evidence.
6. **Check capability and permission separately.** For each tool: is it actually available in this runtime? Is the exact target and operation authorized? A profile, skill or source never grants permission.
7. **Execute.** Use the runtime's real capabilities. If subagents or parallel execution are unavailable, run the workstreams sequentially and say so — never simulate parallel status.
8. **Evaluate and report.** Against the profile's evaluation criteria. Report verified evidence, unknowns and limitations.

## The four dimensions — keep them separate

| Dimension | Question | Where it lives |
|---|---|---|
| **Knowledge** | What does the agent know? | `knowledge`, `source_ids` |
| **Competency** | What can it reason about? | `reasoning_requirements`, `evaluation_criteria` |
| **Execution** | What can it do? | `core_skills`, `tool_requirements`, `execution_procedure` |
| **Authorization** | What is it permitted to do? | `permission_requirements` — granted only by the runtime/user |

A skill document is instructions. A source is information. Neither is a permission.

## Fail closed

Stop and report when the target, scope, identity, permission or tool argument is unclear. Do not claim an integration, a source access, a deployment or a parallel run that was not confirmed.

## Files

- `agentopedia/ROUTING-CONTRACT.md` — the route output contract and capability checks
- `agentopedia/ORCHESTRATION.md` — team model, workstreams, sequential fallback
- `agentopedia/KNOWLEDGE-BASE.md` — memory and retrieval architecture
- `agentopedia/EVALUATION-FRAMEWORK.md` — gates and evidence
- `agentopedia/PERMISSION-MODEL.md` — scope levels and approval
- `agentopedia/INTEGRATION-GUIDE.md` — how to adopt the layer
- `references/` — templates for profiles, skill packages and source records

## Validation

```bash
python3 scripts/validate_agentopedia.py
python3 -m unittest discover -s tests -v
```

The validator checks schemas, unique ids, cross-references, tool capability matches, permission definitions, evaluation criteria and repository integrity. `--network` additionally requests every source URL.
