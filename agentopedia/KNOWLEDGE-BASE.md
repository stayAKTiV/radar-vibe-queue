# Knowledge-base architecture

A modular knowledge system that works with a file tree, a vector store, or both. No database or paid provider is required.

## Layers

| Layer | Scope | Example | Owner |
|---|---|---|---|
| Agent knowledge | one profile | the sources in `source_ids` | profile author |
| Shared organisational | the whole repository | `agentopedia/SOURCE-REGISTRY.json` | maintainer |
| Project knowledge | one project | `docs/`, decision records | project lead |
| Technical documentation | external | official docs linked by source records | publisher |
| Research papers | external | arXiv records | publisher |
| Code and examples | project | repository source | project |
| Operational procedures | project | runbooks | operations |
| Decision records | project | ADRs | lead |
| Lessons learned | project | postmortems | lead |

## Record metadata

Every knowledge item carries:

```yaml
id: source.<slug> | doc.<slug> | decision.<slug>
title: ...
source_url: https://...        # for external material
version: ...                   # version or date
retrieved: YYYY-MM-DD
discipline: [family ids]
owner: who maintains it
refresh_after: YYYY-MM-DD      # when it should be re-checked
license: ...
```

## Retrieval

- Retrieve by **discipline + task stage**, not by loading everything.
- Return passages with their source id and version so a claim can be traced.
- Prefer hybrid retrieval (keyword + vector). Measure recall on a labelled set before tuning generation.
- If retrieval returns nothing, say so. Do not fill the gap from memory and present it as sourced.

## Refresh policy

| Material | Re-check after |
|---|---|
| Standards and specifications | 12 months, or on a new version |
| Official documentation | 6 months |
| Vendor pricing / limits | 3 months |
| Project decision records | on change of the decision |
| Lessons learned | never expires; supersede instead |

`last_verified` in `SOURCE-REGISTRY.json` is the date the URL was actually requested. `scripts/validate_agentopedia.py --network` re-checks them.

## Versioning

- Registries carry `schema_version`.
- A changed record keeps its id; a superseded record is marked, not deleted.
- Generated files (`ONTOLOGY.md`, the research index) are rebuilt from the data modules, never hand-edited.

## RAG compatibility

The registries are plain JSON with stable ids, so they can be chunked and embedded directly:

- one chunk per record, with `id`, `title`, `disciplines`, `version` as metadata;
- the `agent_learning_summary` is the retrieval text for a source record;
- filter by `disciplines` before similarity search.

## Credentials

Credentials never enter the knowledge base, a registry, a prompt or an artifact. A record may name a secret's *location* (e.g. an environment variable name), never its value.
