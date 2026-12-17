# Agentopedia routing contract

The contract between Frontier Router and Agentopedia. Frontier Router decides *that* composition is needed; Agentopedia produces the route.

## Trigger classes

| Class | Example | Route |
|---|---|---|
| Explicit | "Initiate the Agentopedia skill" | full route |
| Team assembly | "Build me a team of AI developers" | full route |
| Multi-discipline build | "Create a 3D robotics application" | full route |
| Equip an agent | "Research and equip a cybersecurity agent" | profile + skills + tools + sources |
| Capability lookup | "Find the appropriate specialist skills for this task" | discovery only |
| Repository continuation | "Continue using the existing RADAR skill repository" | reuse existing skills, no new team |
| Single discipline | "Fix this React bug" | **not** Agentopedia — route directly to the specialist skill |

## Route output

A route is a structured plan. Every field is required; write `none` rather than omitting.

```yaml
outcome: what must exist at the end
constraints: [scope, deadline, budget, evidence standard]
disciplines: [family ids from ONTOLOGY.md]
lead: agent.<id>                 # exactly one accountable lead
workstreams:
  - id: ws-1
    owner: agent.<id>
    inputs: [...]
    outputs: [...]
    depends_on: []
    acceptance: [checkable criterion]
    skills: [skill.<id>]
    tools: [tool.<id>:<capability>]
    sources: [source.<id>]
    permission_check: {scope: read, target: "named path", granted_by: runtime|owner}
handoffs: [{from: ws-1, to: ws-2, artifact: "..."}]
execution_mode: parallel | sequential   # sequential unless the runtime confirms parallel
verification: who checks what, by which method
escalation: [when to stop and ask]
```

## Team rules

- **One accountable lead.** The lead owns the outcome and the final report.
- **Smallest effective team.** Add a specialist only for a distinct, bounded workstream. A one-discipline task gets one profile.
- **Reuse before create.** Check `SKILL-REGISTRY.json` first. Existing RADAR skills take precedence over new packages.
- **Bounded workstreams.** Each has inputs, outputs, dependencies, acceptance criteria and a handoff record.
- **Parallel only when real.** Parallel execution is permitted only when the active runtime confirms independent execution. Otherwise run the same workstreams sequentially and report that fact. Never fabricate parallel status.

## Capability checks (run per workstream, before execution)

1. The profile declares the requirement.
2. The skill package exists at its registered path.
3. The tool is actually available in this runtime.
4. Authorization covers the exact target and operation.
5. The runtime supports the proposed execution mode.
6. A verification path and a rollback/evidence path exist.

A failed check blocks that action. Fall back to a read-only or sequential path, or report the blocker. Do not proceed on an assumption.

## Worked example

> "Create a 3D robotics application."

```yaml
outcome: a runnable 3D robotics application with a simulated robot and a browser view
disciplines: [robotics-physical-ai, 3d-graphics, software-fullstack]
lead: agent.robotics-engineer
workstreams:
  - id: ws-1
    owner: agent.robotics-engineer
    outputs: [robot model, simulation scenario, control loop]
    acceptance: [scenario runs in simulation, control rate measured]
    skills: [skill.ros2-node-engineering]
    tools: [tool.ros2:execute, tool.python:execute]
  - id: ws-2
    owner: agent.threejs-developer
    depends_on: [ws-1]
    outputs: [browser scene showing robot state]
    acceptance: [renders in headless browser, frame time measured]
    skills: [skill.threejs-scene-engineering]
    tools: [tool.node:execute, tool.playwright:execute]
  - id: ws-3
    owner: agent.fullstack-engineer
    depends_on: [ws-1, ws-2]
    outputs: [app shell, state bridge, run instructions]
    acceptance: [end-to-end run recorded]
    skills: [skill.application-engineering]
execution_mode: sequential   # unless the runtime confirms subagents
verification: independent check of the recorded run by a different method
```

Note what is *not* in the team: no AI Architect, no Project Manager, no Documentation Specialist. They would add no distinct workstream.
