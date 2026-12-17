# Deterministic route fixture contract

The fixture set at `tests/fixtures/agentopedia_routes.json` defines expected routing outcomes for ten canonical activation prompts. It is a behavioral contract for a future resolver, not a claim that the current Markdown router already performs semantic classification.

Each case contains a stable ID, the exact prompt, an intent label, and an `expected_route` object. The route object has one accountable `lead`, zero or more bounded `specialists`, selected skill IDs, tool IDs that must be checked at runtime, permission scopes that may be requested, execution-mode constraints, and verification requirements.

## Interpretation rules

`lead` owns the outcome. `specialists` are added only for distinct disciplines. `minimal_team_size` must equal one plus the number of specialists. `skills`, `tools_to_check`, and permission entries describe requirements and checks; they do not imply availability or authorization.

`read-only-first` means discovery or inspection must happen before any write-like action. `sequential` means the fixture does not require parallel execution. `runtime-dependent` means parallelism is permitted only after the active runtime confirms independent execution and permissions.

A resolver should reject a route if an ID is unknown, a planned skill has no executable package, required tools are unavailable, permissions are denied, or verification cannot be performed. It should return requested, granted, and denied permissions separately rather than collapsing them into one boolean.

## Test coverage

The ten cases cover direct activation, AI team assembly, 3D robotics, animation production, Cloudflare auditing, mobile plus AI backend work, cybersecurity research, office assistance, specialist-only discovery, and continuation within the existing RADAR repository.
