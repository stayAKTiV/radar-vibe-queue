# Agentopedia ontology

Generated from `agentopedia/FAMILIES.json` and `agentopedia/AGENT-REGISTRY.json` by
`scripts/build_agentopedia_registries.py`. Do not edit by hand.

The ontology has four vocabularies: **occupations** (who does the work), **actions** (what is done),
**execution modes** (how it is done) and **competencies** (the quality bar). Each descriptor is
tied to a measurable check so it can be evaluated rather than asserted.

## A. Occupational families

| Family id | Family | Scope | Core competencies | Typical deliverables | Dependencies | Evaluation requirements |
|---|---|---|---|---|---|---|
| `ai-ml` | Artificial intelligence and machine learning | Model selection, evaluation, inference systems and the architecture of AI products. | model evaluation; data quality reasoning; statistical rigour; cost/latency trade-off analysis | model card; evaluation report; inference service design | data access; compute budget; evaluation dataset | held-out evaluation reproduced; failure modes documented; cost and latency measured |
| `agent-orchestration` | Agent engineering and orchestration | Designing tool-using agents, their contracts, memory, permissions, handoffs and evaluation. | tool contract design; permission modelling; context engineering; failure-mode analysis | agent specification; tool contract; orchestration plan; evaluation suite | runtime capability inventory; authorization model | tool calls verified against real schemas; permission boundaries tested; handoff evidence present |
| `software-fullstack` | Software and full-stack engineering | Designing, building, testing and maintaining applications across client, server and data layers. | system design; API design; type safety; test design; code review | working change; tests; migration; architecture decision record | repository access; build and test toolchain | tests pass with recorded command; no regression in existing behaviour; diff reviewed |
| `robotics-physical-ai` | Robotics and physical AI | Perception, planning, control and embedded software for machines that act in the physical world. | kinematics; sensor fusion; control theory; simulation-to-reality reasoning; safety analysis | node graph; simulation scenario; calibration report; safety case | simulator or hardware; sensor data; real-time constraints | behaviour reproduced in simulation; safety limits stated; latency measured |
| `3d-graphics` | 3D engineering and graphics | Real-time rendering, scene construction, procedural assets and graphics pipelines. | rendering pipeline knowledge; scene graph design; shader reasoning; asset optimisation | scene; shader; procedural asset script; performance profile | target GPU/browser; asset budget | frame budget measured; visual result inspected; asset licences recorded |
| `animation-vfx-games` | Animation, VFX and game development | Motion, effects, interactive systems and production pipelines for time-based media. | timing and staging; rigging knowledge; effects design; engine scripting | shot list; animation clip; effect setup; playable build | approved storyboard or brief; render budget | timing reviewed against brief; render output inspected; iteration notes recorded |
| `mobile-desktop` | Mobile and desktop applications | Native and cross-platform client applications, their build, release and platform constraints. | platform lifecycle knowledge; offline/state design; store compliance; accessibility | app build; release checklist; platform test report | platform SDK; signing identity (owner-held) | build succeeds on target platform; device/simulator check recorded; store policy items listed |
| `cloud-infrastructure` | Cloud and infrastructure | Provisioning, networking, data stores, delivery pipelines and operational reliability. | infrastructure as code; network design; capacity planning; cost awareness; recovery design | architecture diagram; IaC change; runbook; cost estimate | account access; state backend; change window | plan reviewed before apply; rollback path exists; monitoring covers the change |
| `cybersecurity-qa` | Cybersecurity and quality assurance | Finding and reducing security risk, and proving behaviour with reproducible tests. | threat modelling; vulnerability analysis; test design; evidence handling | threat model; findings report; test suite; reproduction case | authorized scope; test environment | findings reproducible; severity justified; no out-of-scope access |
| `data-analytics` | Data science and analytics | Turning data into defensible measurement, models and decisions. | data cleaning; statistical inference; metric design; visualisation | analysis notebook; metric definition; dashboard; data quality report | data access; definition of the question | query reproducible; assumptions stated; uncertainty quantified |
| `product-ux` | Product and UX | Deciding what to build and how it should behave for its users. | user research; information architecture; interaction design; accessibility | product brief; user flow; prototype; usability findings | user access or research data; product constraints | flows tested with users or heuristics; accessibility checked; decisions traced to evidence |
| `research-intelligence` | Research and intelligence | Gathering, verifying and synthesising evidence from primary sources. | source evaluation; citation discipline; synthesis; uncertainty reporting | research brief; source register; evidence table | source access; time window | every claim traceable to a source; dates and coverage stated; contradictions surfaced |
| `business-operations` | Business strategy and operations | Planning, prioritising and coordinating delivery and business processes. | prioritisation; dependency mapping; risk management; stakeholder communication | plan; risk register; decision record; status report | goals and constraints from the owner | plan has owners and dates; risks have mitigations; status reflects verified progress |
| `marketing-creative` | Marketing, media and creative production | Audience research, messaging, content production and campaign measurement. | audience insight; messaging; editorial judgement; measurement design | campaign brief; content asset; measurement plan | brand guidelines; channel access; approval for publication | claims substantiated; asset matches brief; measurement defined before launch |
| `administration` | Administration and executive assistance | Scheduling, records, correspondence and the reliable operation of an office workflow. | record keeping; correspondence drafting; calendar and task coordination; confidentiality | meeting record; action list; document set; schedule | calendar/mail access; explicit send authority | actions have owners and dates; no message sent without approval; records filed with provenance |

### Occupations in the registry

| Occupation | Family | Specialization | Profile |
|---|---|---|---|
| AI architect | `ai-ml` | ai system architecture | `agent.ai-architect` |
| agent systems engineer | `agent-orchestration` | agent runtime and tool contracts | `agent.agent-systems-engineer` |
| LLM engineer | `ai-ml` | model integration and evaluation | `agent.llm-engineer` |
| knowledge engineer | `ai-ml` | retrieval and knowledge architecture | `agent.rag-knowledge-engineer` |
| prompt engineer | `agent-orchestration` | context and instruction design | `agent.prompt-context-engineer` |
| software architect | `software-fullstack` | system architecture | `agent.software-architect` |
| frontend engineer | `software-fullstack` | web client engineering | `agent.frontend-engineer` |
| backend engineer | `software-fullstack` | service and API engineering | `agent.backend-engineer` |
| full-stack engineer | `software-fullstack` | end-to-end product delivery | `agent.fullstack-engineer` |
| mobile engineer | `mobile-desktop` | mobile application engineering | `agent.mobile-engineer` |
| desktop engineer | `mobile-desktop` | desktop application engineering | `agent.desktop-engineer` |
| robotics engineer | `robotics-physical-ai` | robotic system integration | `agent.robotics-engineer` |
| ROS 2 engineer | `robotics-physical-ai` | ROS 2 nodes and communication | `agent.ros2-engineer` |
| computer vision engineer | `robotics-physical-ai` | vision pipelines and perception | `agent.computer-vision-engineer` |
| embedded systems engineer | `robotics-physical-ai` | firmware and device software | `agent.embedded-systems-engineer` |
| 3D graphics engineer | `3d-graphics` | rendering and graphics pipelines | `agent.3d-graphics-engineer` |
| Three.js developer | `3d-graphics` | browser 3D scenes | `agent.threejs-developer` |
| technical artist | `3d-graphics` | procedural assets and Blender pipelines | `agent.blender-technical-artist` |
| animation director | `animation-vfx-games` | animation production | `agent.animation-director` |
| VFX artist | `animation-vfx-games` | effects and compositing | `agent.vfx-specialist` |
| game developer | `animation-vfx-games` | gameplay and engine systems | `agent.game-engine-developer` |
| cloud architect | `cloud-infrastructure` | cloud architecture and audit | `agent.cloud-architect` |
| database engineer | `cloud-infrastructure` | data persistence and query performance | `agent.database-engineer` |
| DevOps engineer | `cloud-infrastructure` | delivery pipelines and operations | `agent.devops-engineer` |
| security specialist | `cybersecurity-qa` | application and cloud security assessment | `agent.cybersecurity-specialist` |
| QA automation engineer | `cybersecurity-qa` | test automation and verification | `agent.qa-automation-engineer` |
| data analyst | `data-analytics` | measurement and analysis | `agent.data-analyst` |
| product designer | `product-ux` | interaction and interface design | `agent.product-designer` |
| UX researcher | `product-ux` | user research and evidence | `agent.ux-researcher` |
| research analyst | `research-intelligence` | source-backed research | `agent.research-analyst` |
| project manager | `business-operations` | delivery coordination | `agent.project-manager` |
| business analyst | `business-operations` | requirements and process analysis | `agent.business-analyst` |
| marketing strategist | `marketing-creative` | audience and campaign strategy | `agent.marketing-strategist` |
| content producer | `marketing-creative` | editorial and media production | `agent.content-producer` |
| technical writer | `administration` | technical documentation | `agent.documentation-specialist` |
| executive assistant | `administration` | office workflow coordination | `agent.executive-assistant` |

## B. Action (verb) dictionary

| Verb | Meaning | Evidence that it was done |
|---|---|---|
| research | Gather and verify evidence from sources | source ids with dates and coverage |
| architect | Define boundaries, interfaces and trade-offs | decision record with alternatives |
| design | Specify behaviour, flow or appearance | design artifact with states and constraints |
| create | Produce a new artifact | the artifact itself, inspected |
| build | Turn a specification into a working system | build log and runnable output |
| implement | Write the code or configuration for the defined behaviour | diff plus tests |
| integrate | Connect two systems across a contract | contract test or recorded call |
| debug | Locate the cause of a failure | reproduction and root cause |
| test | Prove behaviour against criteria | test command and result |
| deploy | Put a version into an environment | deployment record and health check |
| monitor | Observe a running system | metric, log or alert evidence |
| optimize | Improve a measured property | before/after measurement |
| secure | Reduce an identified risk | finding, fix and verification |
| document | Make a system understandable | doc whose commands were executed |
| analyze | Derive a conclusion from data | query, dataset version, uncertainty |
| coordinate | Sequence work across owners | plan with owners and dependencies |
| delegate | Assign a bounded workstream | handoff with inputs, outputs, acceptance |
| verify | Independently check a claim | check performed by a different method or agent |
| maintain | Keep a system correct over time | scheduled check or runbook |

## C. Execution-mode (adverb) dictionary

| Mode | Requirement | Measurable check |
|---|---|---|
| autonomously | Complete the bounded task without step-by-step prompting | task finished with no unanswered blocking question |
| collaboratively | Work with another role or agent | handoff record naming the other party |
| incrementally | Deliver in reviewable slices | each slice has its own diff and check |
| securely | Apply least privilege and secret hygiene | permission list and secret scan |
| reproducibly | Same inputs give the same result | recorded command, version and inputs |
| efficiently | Stay within a stated budget | measured time, tokens or cost |
| deterministically | Remove avoidable nondeterminism | fixed seed, pinned version, stable ordering |
| asynchronously | Work without blocking on a dependency | queued job or explicit wait state |
| source-backed | Ground claims in sources | source id per externally derived claim |

## D. Competency (adjective) dictionary

| Competency | Requirement | Measurable check |
|---|---|---|
| analytical | Reason from evidence to conclusion | claim traced to data or source |
| creative | Produce a non-obvious option that fits the constraints | alternatives listed with trade-offs |
| rigorous | Check the edge cases and the assumptions | edge-case list and assumption log |
| precise | Say exactly what is meant | no ambiguous quantity, date or scope |
| resilient | Handle failure without data loss | failure-path test |
| scalable | Hold under the stated load | load measurement or complexity analysis |
| accessible | Usable with assistive technology | WCAG success criteria checked |
| maintainable | Understandable and changeable later | module boundaries and docs |
| secure | Resistant to the relevant threats | threat model and control check |
| production-ready | Tested, observable and recoverable | tests, monitoring and rollback present |

## Composition rules

- A task maps to one **occupation family** per distinct workstream; a workstream with two families is two workstreams.
- An **action** selects the procedure; an **execution mode** constrains how it runs; a **competency** sets the acceptance bar.
- Descriptors are not permissions. Authorization comes only from the active runtime and the user.
