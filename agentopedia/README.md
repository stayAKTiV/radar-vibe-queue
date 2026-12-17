# Agentopedia

Agentopedia is a portable encyclopedia and engineering skill bank for RADAR VIBE QUEUE. It provides structured discovery and governance artifacts for specialist agents; it does not deploy agents, grant access, or replace Frontier Router.

## Contents

- `ONTOLOGY.md`: occupations and descriptor vocabularies.
- `ROUTING-CONTRACT.md`: minimal-team routing and capability checks.
- `AGENT-PROFILE.schema.json`, `SKILL-PACKAGE.schema.json`: portable contracts.
- `*-REGISTRY.json`: profiles, skills, tools, and sources.
- `EVALUATION-FRAMEWORK.md`: evidence-based quality gates.
- `PERMISSION-MODEL.md`: least privilege and approval boundaries.
- `INTEGRATION-GUIDE.md`: how to adopt the layer.

Use `python3 scripts/validate_agentopedia.py` before committing changes. Registries are intentionally plain JSON so other runtimes can consume them without a database or paid provider.
