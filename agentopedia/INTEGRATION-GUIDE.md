# Integration guide

1. Keep `skills/frontier-router` as the first-pass entry point.
2. When a request needs discovery or composition, load `skills/agentopedia`.
3. Read registry metadata first; load only selected profiles and skill packages next.
4. Prefer existing `skills/*` entries before adding a new Agentopedia package.
5. Verify tools and permissions independently in the active environment.
6. Execute sequentially when subagents are unavailable and label the fallback.
7. Run `python3 scripts/validate_agentopedia.py` and the regression tests.

The JSON registries are intentionally provider-neutral. An adapter may map them to another orchestrator, RAG store, or MCP runtime without changing the source contracts.
