# Integration guide

## For an agent using this repository

1. Keep `skills/frontier-router` as the first-pass entry point.
2. When the request needs specialist discovery or team composition, load `skills/agentopedia/SKILL.md`.
3. Read the registry metadata first (`AGENT-REGISTRY.json`, `SKILL-REGISTRY.json`); load only the selected profiles and skill packages.
4. Prefer existing `skills/*` packages before adding a new one.
5. Verify tool availability and authorization independently in the active environment.
6. Execute sequentially when subagents are unavailable, and label the fallback.
7. Run `python3 scripts/validate_agentopedia.py` and the tests before committing a registry change.

## For a maintainer

```bash
# 1. edit the data modules
$EDITOR agentopedia/AGENT-REGISTRY.json agentopedia/SKILL-REGISTRY.json agentopedia/SOURCE-REGISTRY.json
# 2. regenerate registries, ontology and research index
python3 scripts/build_agentopedia_registries.py
# 3. validate
python3 scripts/validate_agentopedia.py
# 4. run the tests
python3 -m unittest discover -s tests -v
# 5. rebuild the PDF index (dependency-free)
python3 scripts/build_research_index_pdf.py
```

Never hand-edit `agentopedia/ONTOLOGY.md`, `agentopedia/*-REGISTRY.json` or `docs/research/agentopedia-research-index.md` — they are generated.

## Adding a specialist profile

1. Add an entry to `agentopedia/AGENT-REGISTRY.json` (see `skills/agentopedia/references/agent-profile-template.md`).
2. Reference only tools and capabilities that exist in `TOOLS`, and skills that exist in `SKILLS`.
3. Give at least two checkable `evaluation_criteria`.
4. Regenerate and validate.

## Adding a skill package

1. Create `skills/<name>/SKILL.md` with `name` and `description` frontmatter.
2. Add an entry to `agentopedia/SKILL-REGISTRY.json` with its `path` and `source_ids`.
3. Regenerate and validate — the validator fails if a skill directory on disk is unregistered.

## Adding a source

1. Request the URL and confirm it resolves.
2. Add a `SOURCES` entry with `last_verified` set to today.
3. Set `direct_pdf_url` only if the URL returned `application/pdf`.
4. Regenerate; the research index and PDF are rebuilt from the registry.

## Adapters

The registries are plain JSON with stable ids, so another orchestrator, RAG store or MCP runtime can consume them without changing the contracts:

- **RAG**: one chunk per record, metadata = `id`, `disciplines`, `version`.
- **Orchestrator**: read `AGENT-REGISTRY.json`, filter by `occupation_family` and `triggers`.
- **MCP**: map `tool_requirements[].tool` to a connected server's tools at runtime; never assume a mapping.

## What this layer does not do

- It does not deploy agents.
- It does not grant permissions.
- It does not guarantee a tool is connected.
- It does not replace Frontier Router.
