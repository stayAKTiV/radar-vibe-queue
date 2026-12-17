---
name: cloudflare-worker-audit
description: Audit a Cloudflare Workers, Pages, D1, R2 or KV application for correctness, security, cost and reliability. Use when asked to review or audit a Cloudflare application, its bindings, limits or configuration.
---

# Cloudflare Application Audit

Audit against the observed configuration, not the diagram. Every finding cites what was actually seen.

## Inputs

- The repository (wrangler.toml / wrangler.jsonc, worker source, migrations) and, if available, the deployed configuration.
- The authorized scope: which account, zone and environment may be inspected.
- The user's concern: cost, security, reliability, or all three.

## Procedure

1. **Confirm scope and access.** Which account, zone and environment. Read-only unless the user authorized changes.
2. **Inventory the surface.** Routes, triggers (fetch, scheduled, queue), bindings (D1, R2, KV, Durable Objects, AI), environment variables and secrets (names only).
3. **Check correctness.** Request handling, error paths, `waitUntil` usage, CPU-time limits, subrequest limits, streaming responses.
4. **Check security.** Auth on every route, input validation, CORS, secret handling (never in vars), D1 query parameterisation, R2/KV access control, rate limiting.
5. **Check cost and limits.** Request volume, D1 row reads/writes, R2 operations, KV reads, log volume. Name the limit that is closest.
6. **Check reliability.** Retries, timeouts, idempotency, observability (logs, analytics), rollback path.
7. **Report.** Findings ordered by severity, each with: what was observed, why it matters, the fix, effort, and whether it needs a deploy.

## Quality standards

- Every finding cites the file and line, or the observed configuration.
- No change applied without explicit approval.
- Severity has a stated rationale.
- What could not be checked (e.g. live account) is listed.

## Security

- Never print secret values; report only the variable name and where it is set.
- Do not run load tests against a production zone without authorization.

## References

`source.cloudflare`, `source.cloudflare-workers`, `source.cloudflare-d1`, `source.cloudflare-r2`, `source.cloudflare-kv`, `source.cloudflare-pages`, `source.owasp-top10`.
