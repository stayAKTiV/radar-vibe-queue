# Agentopedia

Universal agent encyclopedia and engineering skill bank for RADAR VIBE QUEUE.

Agentopedia is the specialist-discovery and capability-mapping layer behind Frontier Router. It answers: *which specialist roles does this task need, which skill packages do they load, which tools must be available, which sources back their claims, and how is the result verified?*

It is a registry and a routing contract. It does not deploy agents, grant access, or replace Frontier Router.

## Contents

| File | Purpose |
|---|---|
| `ONTOLOGY.md` | Occupational families, action/execution/competency vocabularies (generated) |
| `ROUTING-CONTRACT.md` | Route output contract, team rules, capability checks, worked example |
| `ORCHESTRATION.md` | Team model, workstreams, handoffs, sequential fallback |
| `KNOWLEDGE-BASE.md` | Knowledge layers, metadata, retrieval, refresh policy |
| `EVALUATION-FRAMEWORK.md` | Four evaluation dimensions and the completion gates |
| `PERMISSION-MODEL.md` | Scope levels, approval, denial handling |
| `INTEGRATION-GUIDE.md` | How to adopt, extend and regenerate |
| `AGENT-PROFILE.schema.json` | JSON Schema for an agent profile |
| `SKILL-PACKAGE.schema.json` | JSON Schema for a skill package record |
| `FAMILIES.json` | 15 occupational families with competencies, deliverables and evaluation requirements |
| `AGENT-REGISTRY.json` | 36 specialist profiles |
| `SKILL-REGISTRY.json` | 22 skill packages (existing RADAR skills + new specialists) |
| `TOOL-REGISTRY.json` | 38 tool capabilities |
| `SOURCE-REGISTRY.json` | 152 verified research sources |

## Quick start

```bash
python3 scripts/validate_agentopedia.py
python3 -m unittest discover -s tests -v
```

## Regenerating

`ONTOLOGY.md` and the research index are generated from the JSON registries:

```bash
python3 scripts/build_agentopedia_registries.py
```

## Design rules

- **Four dimensions stay separate:** knowledge, competency, execution, authorization.
- **A skill is instructions, not a permission.**
- **Smallest effective team:** one lead, specialists only for distinct workstreams.
- **No fabricated capability:** a tool is available only if the runtime confirms it.
- **No fabricated parallelism:** sequential fallback is the default and is reported as such.
- **No fabricated sources:** `direct_pdf_url` is null unless a PDF URL was verified.
