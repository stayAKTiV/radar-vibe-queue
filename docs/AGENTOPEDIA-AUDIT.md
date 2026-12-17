# Agentopedia integration audit

Audit performed 2026-12-17 against `stayAKTiV/radar-vibe-queue` at `main` = `817014a`
("Add immersive image animation skill"), branch `feat/agentopedia-skill-bank`.

## 1. Existing architecture

| Layer | What exists |
|---|---|
| Entry point | `SKILL.md` (root) and `skills/frontier-router/SKILL.md` — first-pass, project-aware router |
| Sub-router | `skills/radar-vibe-queue/SKILL.md` — narrower router for this repository's workflow pack |
| Manifest | `queue.json` v1.5.0 — `root_skill`, `modules[]` (id, file, skill, triggers), `skills[]` |
| Prompts | `queues/*.md` — one copy-ready prompt per workflow, plus `queues/00-router.md` |
| Skills | `skills/<name>/SKILL.md` with YAML frontmatter; some carry `references/` |
| Docs | `AGENTS.md`, `QUEUE.md`, `README.md`, `SOURCE_NOTES.md` |
| Tooling | **none** — no package manager, no CI workflow, no tests, no validator |

## 2. Existing inventory (verified, not assumed)

- **13 skill directories** on disk: frontier-router, radar-vibe-queue, radar-meta,
  universal-agent-architect, application-engineering, web-development, lovable-vibecode,
  debug-incident, market-intelligence, code-language, authorized-product-study,
  agent-continuation, immersive-image-animation.
- **14 queue modules** in `queue.json` (13 skills + `radar-release-portal`, which reuses
  `web-development`).
- `queue.json` v1.5.0 listed 13 skills and 14 modules — consistent with disk.
- No duplicate module ids; every manifest path resolved.

## 3. Missing capabilities

1. No structured occupational ontology — routing was prose-only.
2. No machine-readable agent, skill, tool or source registry.
3. No JSON schemas, so no way to validate a new entry.
4. No separation of knowledge / competency / execution / authorization.
5. No team-composition contract, workstream model or sequential fallback.
6. No research-source library with traceable metadata.
7. No automated validation, no tests, no CI.
8. No executable router — routing behaviour could only be checked by reading prose.

## 4. Integration opportunities

- Frontier Router already had a step for "use Agentopedia when composition is requested";
  it needed a real layer behind it.
- `queue.json` is the natural manifest for a new module and new skill paths.
- The existing 13 skills are the first entries of the skill registry — reuse before create.
- A dependency-free Python validator fits a docs-only repository (no install step).

## 5. Conflicts and duplication

- The previous pass on this branch had 30 near-identical agent profiles, 11 skills,
  15 tools and 26 sources, with tautological tests (e.g. asserting a list is non-empty)
  and no CI. It was replaced rather than extended.
- No existing skill was renamed, deleted or rewritten. `skills/frontier-router/SKILL.md`
  gained two lines (a worked composition example and a permission note); its procedure
  was already correct.
- `README.md` counts were stale (13 skills / 14 prompts) and were corrected to 22 / 15.

## 6. Implementation sequence (as executed)

1. Audit and inventory.
2. Registries: families, agents, skills, tools, sources (JSON, single source of truth).
3. Schemas + validator + negative tests.
4. Ontology and research index generated from the registries; PDF built by
   `scripts/build_research_index_pdf.py` (dependency-free, base-14 fonts).
5. Eight new specialist skill packages; existing skills registered unchanged.
6. Deterministic router + 10 activation tests + regression tests.
7. Frontier Router, `queue.json`, `README.md` integration.
8. CI workflow; commit; draft PR.

## 7. Known limitations

- The router is a keyword/structure classifier, not a language model; ambiguous prompts
  fall through to `activate: false` by design.
- Profiles are definitions, not deployed agents. No connector is assumed or claimed.
- `--network` source checks are opt-in (CI runs offline validation only).
- Parallel execution is never claimed; the router always returns `sequential`.
