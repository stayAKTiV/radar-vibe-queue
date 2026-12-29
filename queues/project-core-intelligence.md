# Project Core Intelligence — Deep Project Reconnaissance

Primary skill: skills/project-core-intelligence/SKILL.md

## Mission

Build a source-backed, current understanding of the target project: its origin, purpose, stack, architecture, implemented capabilities, build/test/release systems, dependencies, integrations, history, constraints, known defects and unverified areas.

## Agent instructions

1. Identify the exact repository, branch, commit and working-tree state.
2. Read all applicable repository instructions and existing architecture/continuity documents.
3. Inspect repository metadata, history, directory structure, manifests, lockfiles, build scripts, workflows, source entry points, tests, assets, submodules and deployment configuration.
4. Reconstruct architecture and critical user/data flows across UI, domain logic, services, persistence, native/platform layers and deployment.
5. Inventory product features with explicit statuses: implemented and verified; implemented but unverified; partial; prototype; documented/planned; disabled; broken/regressed; unknown.
6. Verify build and test commands from manifests/workflows. Run safe checks only when tools and resources are available. Record actual results.
7. Inspect recent commits, PRs, issues, CI runs and design/architecture decisions. Separate historical reports from current evidence.
8. Map integrations and configuration names without exposing secret values.
9. Record product invariants, security boundaries, risks, technical debt and unresolved questions.
10. Create or update the smallest useful project knowledge pack in the target repository, following existing documentation conventions.
11. Produce an Agent Entry Brief for the next implementation task.
12. Do not begin unrelated feature work, deploy, publish, merge, delete, alter production data or change permissions during reconnaissance.

## CINEMAN first-use focus

For remRADAR/cineman, map the shared Kotlin/Compose Multiplatform application, Android/Android TV app, web workspace, provider service, native player dependencies, submodules, branding assets, CI workflows and deployment topology. Trace Cinema and Live TV user journeys end-to-end. Verify the current state of the HLS/web player, native playback, provider adapters, regional routing, route contracts, Android TV D-pad behaviour and mobile layouts.

Treat existing project identifiers as potentially historical: the README says iPMAN TV, Gradle root name is Nuvio, Android namespace is com.nuvio.android, and Android application ID is com.ipman.tv. Investigate before renaming or standardising any of them.

Do not assume historical CI results still apply. Recheck current workflow runs and test evidence.

## Deliverable

Return project identity and origin; architecture and technology stack; repository/subsystem map; feature inventory with evidence-based status; build/test/release guide; integration/configuration map; history and major decisions; known issues and risk register; product invariants and security boundaries; unknowns and access blockers; Agent Entry Brief and recommended next implementation sequence.

Do not modify product code during this task. Documentation updates that capture verified project knowledge are allowed.