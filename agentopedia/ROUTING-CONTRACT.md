# Agentopedia routing contract

## Trigger classes

Activate for specialist discovery, team assembly, agent equipping, tool/knowledge mapping, or explicit Agentopedia/RADAR repository continuation. Route simple single-discipline tasks directly to an existing specialist.

## Required route output

A route is a structured plan containing: requested outcome, disciplines, selected profiles, selected skills, source records, tool requirements, permission checks, workstreams, dependencies, acceptance criteria, escalation points, and evidence-report format.

## Team rules

One accountable lead owns the outcome. Add specialists only for distinct bounded workstreams. Each workstream has an input, output, dependency, acceptance criterion, and handoff record. Parallel work is permitted only when the active runtime confirms independent execution; otherwise run the same workstreams sequentially and report that fact.

## Capability checks

1. Profile requirement is declared.
2. Skill/package exists.
3. Tool/API/MCP is actually available.
4. Authorization covers the exact target and operation.
5. Runtime supports the proposed execution mode.
6. Verification and rollback/evidence path exists.

A failed check blocks that action or routes to a safe read-only/sequential fallback.
