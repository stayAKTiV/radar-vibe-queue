# Application Deployment & Infrastructure — Queue Prompt

Primary specialist: `skills/application-deployment-engineer/SKILL.md`.

## Route

Use for end-to-end application deployment, production hosting, infrastructure provisioning, persistent database/storage, authentication, APIs, CI/CD, domains/TLS, monitoring, backups, and live release verification.

Supporting specialists, only when needed:
- `skills/application-engineering/SKILL.md` — application architecture and implementation.
- `skills/radar-infrastructure-ops/SKILL.md` — RADAR Cloudflare/Render/DNS conventions.
- `skills/radar-connector-integration/SKILL.md` — APIs, MCP, OAuth, webhooks.
- `skills/radar-browser-qa-release/SKILL.md` — live browser QA and release evidence.
- `skills/debug-incident/SKILL.md` — active deployment outage or failure.

## Execution prompt

> Read the deployment specialist skill and the target repository's instructions. Identify the exact application, repository, branch, environment, desired outcome, available tools/accounts, and authorization scope.
>
> Audit the real code and connected provider resources: framework/runtime, frontend/backend, build/start commands, hosting, APIs, database/migrations, persistent file storage, auth, secrets, DNS/TLS, jobs, email/notifications, CI/CD, monitoring, backups, and current deployment. Do not infer that a service exists because code references it.
>
> Design the smallest compatible architecture. Reuse existing services and project conventions. For RADAR projects, evaluate Cloudflare, Render, GitHub, and Supabase first where they fit. Do not force migration or duplicate resources. Identify material costs before provisioning.
>
> Provision and connect only required resources within authorization. Implement secure bindings, persistent data/storage, migrations, auth/authorization, API/webhook/job integrations, domain/TLS, CI/CD, monitoring, and backups as applicable. Never expose credentials or store uploads on ephemeral disks.
>
> Deploy only to the authorized environment. Run real builds/tests and live smoke/integration checks. Verify database CRUD and persistence after restart/redeploy, real file upload/retrieval, auth boundaries, API calls, jobs, domain/TLS, health endpoints, and rollback path as applicable. Fix in-scope defects and retest. Build success alone is not deployment acceptance.
>
> Do not delete/overwrite production data, reset databases, rotate credentials, change permissions/nameservers, incur unapproved charges, or make irreversible production changes without required authorization. If blocked, state the exact blocker and continue independent work.
>
> Report architecture, exact changes/resources, commit/branch/deployment identifiers, verified evidence, failures/blocks, unverified items, security/data/backup status, costs, rollback, and next approval gate. Never claim success without direct evidence.

## Acceptance statuses

Use `VERIFIED`, `FAILED`, `BLOCKED`, or `NOT APPLICABLE` for each production acceptance check. Explicitly list what remains unverified.
