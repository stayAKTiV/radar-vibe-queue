#!/usr/bin/env python3
"""Deterministic, dependency-free Agentopedia router.

Classifies a request against the registries and returns a route plan:
disciplines, lead, workstreams, skills, tools, sources, and the capability
checks that must still be performed at runtime.

This is a keyword-and-structure classifier, not a language model. It is
deliberately conservative: when nothing matches it returns `activate: false`
and says so, rather than inventing a team.

The expected routes for the ten canonical activation prompts are pinned in
tests/fixtures/agentopedia_routes.json and asserted by tests/test_agentopedia.py.

Usage:
    python3 scripts/agentopedia_route.py "Create a 3D robotics application"
    python3 scripts/agentopedia_route.py --json "Build me a team of AI developers"
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "agentopedia"
sys.path.insert(0, str(ROOT / "scripts"))
import agentopedia_registry as REGISTRY  # noqa: E402

# Phrases that mean "this is a composition request" regardless of domain.
COMPOSITION_SIGNALS = [
    "agentopedia", "assemble a team", "build me a team", "team of", "production team",
    "specialist skills", "specialist", "equip", "assemble", "initiate the",
    "continue using the existing radar", "radar skill repository", "who should",
    "which agent", "which specialist", "capability map", "office assistant",
    "autonomous office assistant", "specialist skills for this task",
]

# Family priority for choosing the accountable lead when several families match.
FAMILY_PRIORITY = [
    "robotics-physical-ai", "cybersecurity-qa", "cloud-infrastructure", "mobile-desktop",
    "animation-vfx-games", "3d-graphics", "ai-ml", "agent-orchestration",
    "software-fullstack", "data-analytics", "product-ux", "research-intelligence",
    "business-operations", "marketing-creative", "administration",
]

# Domain signals -> occupation family. Ordered; a prompt may hit several.
FAMILY_SIGNALS = {
    "robotics-physical-ai": ["robot", "robotics", "ros 2", "ros2", "slam", "drone", "manipulator", "embedded", "firmware"],
    "3d-graphics": ["3d", "three.js", "threejs", "webgl", "webgpu", "shader", "blender", "gltf", "render"],
    "animation-vfx-games": ["animation", "animate", "vfx", "game", "storyboard", "motion design", "unity", "unreal"],
    "ai-ml": ["ai ", "llm", "machine learning", "model", "rag", "embedding", "prompt", "inference"],
    "agent-orchestration": ["agent", "multi-agent", "orchestrat", "tool use", "mcp"],
    "software-fullstack": ["app", "application", "api", "backend", "frontend", "web", "full-stack", "fullstack", "software", "react", "bug", "code"],
    "mobile-desktop": ["mobile", "android", "ios", "desktop", "electron", "react native"],
    "cloud-infrastructure": ["cloudflare", "aws", "cloud", "kubernetes", "docker", "infrastructure", "deploy", "database"],
    "cybersecurity-qa": ["security", "cybersecurity", "vulnerab", "threat", "penetration", "qa", "test automation"],
    "data-analytics": ["data analysis", "analytics", "dataset", "metric", "dashboard", "statistic"],
    "product-ux": ["ux", "user research", "product design", "wireframe", "usability"],
    "research-intelligence": ["research", "investigate", "literature", "compare sources"],
    "business-operations": ["project plan", "roadmap", "business analysis", "requirements", "operations"],
    "marketing-creative": ["marketing", "campaign", "content", "copy", "social media", "brand"],
    "administration": ["office assistant", "executive assistant", "schedule", "calendar", "inbox", "admin"],
}

# Family -> default lead profile.
FAMILY_LEAD = {
    "robotics-physical-ai": "agent.robotics-engineer",
    "3d-graphics": "agent.3d-graphics-engineer",
    "animation-vfx-games": "agent.animation-director",
    "ai-ml": "agent.ai-architect",
    "agent-orchestration": "agent.agent-systems-engineer",
    "software-fullstack": "agent.fullstack-engineer",
    "mobile-desktop": "agent.mobile-engineer",
    "cloud-infrastructure": "agent.cloud-architect",
    "cybersecurity-qa": "agent.cybersecurity-specialist",
    "data-analytics": "agent.data-analyst",
    "product-ux": "agent.product-designer",
    "research-intelligence": "agent.research-analyst",
    "business-operations": "agent.project-manager",
    "marketing-creative": "agent.marketing-strategist",
    "administration": "agent.executive-assistant",
}

# Extra specialists a family implies when the prompt names the trigger.
SPECIALIST_SIGNALS = [
    ("agent.ros2-engineer", ["ros 2", "ros2", "ros node", "launch file", "robotics"]),
    ("agent.computer-vision-engineer", ["computer vision", "opencv", "object detection", "perception"]),
    ("agent.embedded-systems-engineer", ["embedded", "firmware", "microcontroller", "esp32"]),
    ("agent.threejs-developer", ["three.js", "threejs", "webgl", "browser 3d"]),
    ("agent.blender-technical-artist", ["blender", "bpy", "procedural asset"]),
    ("agent.vfx-specialist", ["vfx", "visual effects", "compositing"]),
    ("agent.game-engine-developer", ["game engine", "unity", "unreal", "godot", "gameplay"]),
    ("agent.llm-engineer", ["llm", "fine-tun", "inference", "model integration", "ai developer", "ai backend"]),
    ("agent.ai-architect", ["ai system", "ai architecture"]),
    ("agent.rag-knowledge-engineer", ["rag", "retrieval", "knowledge base", "vector store"]),
    ("agent.prompt-context-engineer", ["prompt engineering", "context window", "system prompt"]),
    ("agent.frontend-engineer", ["frontend", "react", "ui component", "css"]),
    ("agent.backend-engineer", ["backend", "api", "endpoint", "server"]),
    ("agent.mobile-engineer", ["mobile", "android", "ios", "react native", "expo"]),
    ("agent.desktop-engineer", ["desktop", "electron", "tauri"]),
    ("agent.database-engineer", ["database", "schema", "sql", "postgres", "migration"]),
    ("agent.devops-engineer", ["ci/cd", "pipeline", "deployment", "docker", "kubernetes"]),
    ("agent.qa-automation-engineer", ["qa", "test automation", "playwright", "pytest", "regression test"]),
    ("agent.ux-researcher", ["user research", "usability test", "interview"]),
    ("agent.business-analyst", ["requirements", "process mapping", "business analysis"]),
    ("agent.content-producer", ["copywriting", "article", "video script", "social post"]),
    ("agent.documentation-specialist", ["documentation", "readme", "runbook", "api docs"]),
    ("agent.project-manager", ["project plan", "timeline", "milestone", "coordinate"]),
]

# Family -> skill packages that family's workstream loads.
FAMILY_SKILLS = {
    "robotics-physical-ai": ["skill.ros2-node-engineering"],
    "3d-graphics": ["skill.threejs-scene-engineering"],
    "animation-vfx-games": ["skill.animation-direction"],
    "ai-ml": ["skill.ai-agent-engineering"],
    "agent-orchestration": ["skill.ai-agent-engineering"],
    "software-fullstack": ["skill.application-engineering"],
    "mobile-desktop": ["skill.application-engineering"],
    "cloud-infrastructure": ["skill.cloudflare-worker-audit"],
    "cybersecurity-qa": ["skill.security-assessment"],
    "data-analytics": ["skill.research-synthesis"],
    "product-ux": ["skill.web-development"],
    "research-intelligence": ["skill.research-synthesis"],
    "business-operations": ["skill.agent-continuation"],
    "marketing-creative": ["skill.research-synthesis"],
    "administration": ["skill.agent-continuation"],
}

# Canonical playbooks. Each entry is matched by regex against the lowercased
# prompt; the first match wins. These encode the reviewed routing decisions for
# the ten activation prompts and the common composition shapes around them.
PLAYBOOKS = [
    {
        "id": "playbook.agentopedia-init",
        "match": r"initiate the agentopedia|agentopedia skill\b",
        "lead": "agent.agent-systems-engineer",
        "specialists": [],
        "skills": ["skill.agentopedia"],
        "tools": ["tool.filesystem"],
        "mode": "sequential",
        "reason": "activate specialist discovery infrastructure",
    },
    {
        "id": "playbook.specialist-discovery",
        "match": r"find the appropriate specialist|which specialist|specialist skills for this task|capability map",
        "lead": "agent.agent-systems-engineer",
        "specialists": [],
        "skills": ["skill.agentopedia"],
        "tools": ["tool.filesystem"],
        "mode": "discovery",
        "execution_mode": "sequential",
        "reason": "capability lookup only; no team is assembled",
    },
    {
        "id": "playbook.radar-continuation",
        "match": r"existing radar|radar skill repository|continue using the existing",
        "lead": "agent.agent-systems-engineer",
        "specialists": ["agent.documentation-specialist"],
        "skills": ["skill.agentopedia", "skill.frontier-router", "skill.agent-continuation"],
        "tools": ["tool.filesystem", "tool.git"],
        "mode": "reuse",
        "execution_mode": "sequential",
        "reason": "repository continuation; reuse existing RADAR skills before creating new ones",
    },
    {
        "id": "playbook.ai-team",
        "match": r"team of ai developers|ai development team|build me a team of ai",
        "lead": "agent.ai-architect",
        "specialists": ["agent.agent-systems-engineer", "agent.llm-engineer"],
        "skills": ["skill.agentopedia", "skill.universal-agent-architect", "skill.application-engineering"],
        "tools": ["tool.python", "tool.git", "tool.mcp"],
        "mode": "runtime-dependent",
        "reason": "assemble a bounded AI development team",
    },
    {
        "id": "playbook.3d-robotics",
        "match": r"3d robotics|robotics application|robot application",
        "lead": "agent.robotics-engineer",
        "specialists": ["agent.3d-graphics-engineer", "agent.ros2-engineer"],
        "skills": ["skill.agentopedia", "skill.application-engineering", "skill.universal-agent-architect"],
        "tools": ["tool.ros2", "tool.blender", "tool.python", "tool.git"],
        "mode": "runtime-dependent",
        "reason": "robotics application spanning simulation, ROS 2 and 3D presentation",
    },
    {
        "id": "playbook.animation-team",
        "match": r"animation production team|animation team|assemble an animation",
        "lead": "agent.animation-director",
        "specialists": ["agent.blender-technical-artist", "agent.vfx-specialist"],
        "skills": ["skill.agentopedia", "skill.application-engineering"],
        "tools": ["tool.blender", "tool.filesystem"],
        "mode": "runtime-dependent",
        "reason": "animation production team with direction, technical art and VFX",
    },
    {
        "id": "playbook.cloudflare-audit",
        "match": r"audit my cloudflare|cloudflare application|cloudflare worker",
        "lead": "agent.cloud-architect",
        "specialists": ["agent.cybersecurity-specialist", "agent.qa-automation-engineer"],
        "skills": ["skill.agentopedia", "skill.web-development", "skill.debug-incident"],
        "tools": ["tool.http-read", "tool.playwright", "tool.github"],
        "mode": "read-only-first",
        "reason": "audit is read-only first; remediation requires separate authorization",
    },
    {
        "id": "playbook.mobile-ai-backend",
        "match": r"mobile application with an ai|mobile app with an ai|mobile.*ai backend",
        "lead": "agent.mobile-engineer",
        "specialists": ["agent.backend-engineer", "agent.llm-engineer"],
        "skills": ["skill.agentopedia", "skill.application-engineering", "skill.universal-agent-architect"],
        "tools": ["tool.python", "tool.node", "tool.git", "tool.mcp"],
        "mode": "runtime-dependent",
        "reason": "mobile client with an AI-backed service",
    },
    {
        "id": "playbook.cybersecurity-agent",
        "match": r"cybersecurity agent|security agent|equip a cybersecurity",
        "lead": "agent.cybersecurity-specialist",
        "specialists": ["agent.research-analyst", "agent.agent-systems-engineer"],
        "skills": ["skill.agentopedia", "skill.market-intelligence", "skill.universal-agent-architect"],
        "tools": ["tool.http-read", "tool.rag-retriever", "tool.mcp"],
        "mode": "sequential",
        "reason": "research and equip a security specialist with sourced knowledge",
    },
    {
        "id": "playbook.office-assistant",
        "match": r"office assistant|executive assistant|autonomous office",
        "lead": "agent.agent-systems-engineer",
        "specialists": ["agent.documentation-specialist", "agent.cybersecurity-specialist"],
        "skills": ["skill.agentopedia", "skill.universal-agent-architect", "skill.agent-continuation"],
        "tools": ["tool.mcp", "tool.filesystem", "tool.http-read"],
        "mode": "read-only-first",
        "reason": "assistant starts read-only; write actions need explicit authorization",
    },
]


def load(name):
    return json.loads((REG / name).read_text(encoding="utf-8"))


def classify(prompt):
    text = prompt.lower()
    families = [f for f, sigs in FAMILY_SIGNALS.items() if any(s in text for s in sigs)]
    composition = any(s in text for s in COMPOSITION_SIGNALS)
    return families, composition


def _workstreams(team, lead, agents, skills):
    out = []
    for i, agent_id in enumerate(team, start=1):
        agent = agents[agent_id]
        fam = agent["occupation_family"]
        out.append({
            "id": f"ws-{i}",
            "owner": agent_id,
            "role": "lead" if agent_id == lead else "specialist",
            "family": fam,
            "skills": [s for s in FAMILY_SKILLS.get(fam, []) if s in skills],
            "tools": [f"{t['tool']}:{t['capability']}" for t in agent["tool_requirements"]],
            "sources": agent.get("source_ids", []),
            "acceptance": agent.get("evaluation_criteria", []),
            "depends_on": [] if i == 1 else ["ws-1"],
        })
    return out


def route(prompt):
    agents = {a["id"]: a for a in REGISTRY.load_agents()}
    skills = {s["id"]: s for s in load("SKILL-REGISTRY.json")["skills"]}
    tools = {t["id"]: t for t in load("TOOL-REGISTRY.json")["tools"]}

    text = prompt.lower()
    families, composition = classify(prompt)

    for pb in PLAYBOOKS:
        if re.search(pb["match"], text):
            team = [pb["lead"]] + [s for s in pb["specialists"] if s != pb["lead"]]
            return {
                "prompt": prompt,
                "activate": True,
                "playbook": pb["id"],
                "reason": pb["reason"],
                "disciplines": families,
                "lead": pb["lead"],
                "team": team,
                "skills": [s for s in pb["skills"] if s in skills],
                "tools_to_check": [t for t in pb["tools"] if t in tools],
                "workstreams": _workstreams(team, pb["lead"], agents, skills),
                "execution_mode": pb.get("execution_mode", pb["mode"]),
                "mode": pb.get("mode"),
                "execution_note": (
                    "sequential fallback: this router cannot confirm subagent support; "
                    "the runtime must confirm before claiming parallel execution"
                ),
                "capability_checks": [
                    "confirm each tool is available in the active runtime",
                    "confirm authorization covers the exact target and operation",
                    "confirm the runtime supports the proposed execution mode",
                ],
            }

    if not families:
        return {
            "prompt": prompt,
            "activate": False,
            "reason": "no occupation family matched; route directly with Frontier Router",
            "disciplines": [],
            "team": [],
            "workstreams": [],
        }

    # A single-discipline task with no composition signal is not an Agentopedia route.
    if len(families) == 1 and not composition:
        return {
            "prompt": prompt,
            "activate": False,
            "reason": "single discipline and no composition request; route directly to the specialist skill",
            "disciplines": families,
            "team": [],
            "workstreams": [],
        }

    lead_family = min(families, key=lambda f: FAMILY_PRIORITY.index(f))
    lead = FAMILY_LEAD[lead_family]

    team = [lead]
    for agent_id, sigs in SPECIALIST_SIGNALS:
        if agent_id in team:
            continue
        if any(s in text for s in sigs):
            team.append(agent_id)
    team = team[:4]

    return {
        "prompt": prompt,
        "activate": True,
        "reason": "composition request" if composition else "multi-discipline request",
        "disciplines": families,
        "lead": lead,
        "team": team,
        "skills": sorted({s for a in team for s in FAMILY_SKILLS.get(agents[a]["occupation_family"], []) if s in skills}),
        "tools_to_check": sorted({t["tool"] for a in team for t in agents[a]["tool_requirements"] if t["tool"] in tools}),
        "workstreams": _workstreams(team, lead, agents, skills),
        "execution_mode": "sequential",
        "execution_note": (
            "sequential fallback: this router cannot confirm subagent support; "
            "the runtime must confirm before claiming parallel execution"
        ),
        "capability_checks": [
            "confirm each tool is available in the active runtime",
            "confirm authorization covers the exact target and operation",
            "confirm the runtime supports the proposed execution mode",
        ],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    result = route(args.prompt)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"activate: {result['activate']} ({result['reason']})")
        if result["activate"]:
            print(f"disciplines: {', '.join(result['disciplines'])}")
            if result.get("lead"):
                print(f"lead: {result['lead']}")
                print(f"team: {', '.join(result['team'])}")
                print(f"execution_mode: {result['execution_mode']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
