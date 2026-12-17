# Agentopedia integration audit

## Coverage

Audit performed on 2026-12-17 against the reachable `main` branch of `stayAKTiV/radar-vibe-queue`. The requested remote branch `feat/agentopedia-skill-bank` did not exist; a local branch with that name was created from `main`. No remote push or pull request was performed.

## Existing architecture

- `skills/frontier-router/SKILL.md` and root `SKILL.md` are the primary project-aware routing entry points.
- `skills/radar-vibe-queue/SKILL.md` is the narrower queue router.
- `queue.json` indexes 14 focused workflows and 13 importable skills.
- `AGENTS.md`, `QUEUE.md`, and `README.md` define portability, evidence, safety, and import conventions.
- Existing guidance is Markdown/YAML/JSON; there is no application runtime, package manager, CI workflow, or automated test suite in the baseline.

## Existing capabilities

The baseline contains routing, agent architecture, application/web engineering, AI-builder workflows, debugging, market intelligence, code-language review, product study, social intelligence, image animation, and cross-agent continuation.

## Gaps addressed

- No structured occupational ontology or specialist registry.
- No machine-readable skill/tool/source registries or JSON schemas.
- No explicit separation of knowledge, competency, execution, and authorization.
- No reusable team contract, sequential fallback, or Agentopedia activation tests.
- No registry validator or source-index artifact.

## Integration decisions

Agentopedia is additive. Frontier Router remains the primary entry point; its routing procedure now recognizes Agentopedia as a capability-mapping layer. Existing skills remain intact and are preferred before new packages. Agentopedia registries are data, not executable permissions.

## Known limitations

- Registry validation verifies syntax and local references by default; network URL checks are opt-in.
- Profiles are reusable definitions, not deployed agents.
- No external MCP/API connector is assumed or claimed.
- The requested branch and pull request are not available remotely until a GitHub-authorized push is performed.
