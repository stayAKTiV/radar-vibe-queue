#!/usr/bin/env python3
"""Generate stable, reviewable Agentopedia registry files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agentopedia"

def dump(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

families = {
    "ai-architect": ("ai-ml", "AI Architect", "Design governed AI systems", "ai architecture"),
    "agent-systems-engineer": ("agent-orchestration", "Agent Systems Engineer", "Implement tool-using agent workflows", "agent orchestration"),
    "llm-engineer": ("ai-ml", "LLM Engineer", "Build reliable model integrations", "LLM systems"),
    "rag-knowledge-engineer": ("research-intelligence", "RAG and Knowledge Engineer", "Design traceable retrieval systems", "RAG"),
    "prompt-context-engineer": ("agent-orchestration", "Prompt and Context Engineer", "Optimize bounded context contracts", "prompt and context"),
    "software-architect": ("software-fullstack", "Software Architect", "Define maintainable system architecture", "software architecture"),
    "frontend-engineer": ("software-fullstack", "Frontend Engineer", "Build accessible user interfaces", "frontend"),
    "backend-engineer": ("software-fullstack", "Backend Engineer", "Build secure APIs and services", "backend"),
    "fullstack-engineer": ("software-fullstack", "Full-Stack Engineer", "Deliver end-to-end product increments", "full-stack"),
    "mobile-engineer": ("mobile-desktop", "Mobile Engineer", "Build mobile application experiences", "mobile"),
    "desktop-engineer": ("mobile-desktop", "Desktop Engineer", "Build desktop application experiences", "desktop"),
    "robotics-engineer": ("robotics-physical-ai", "Robotics Engineer", "Integrate physical AI systems", "robotics"),
    "ros2-engineer": ("robotics-physical-ai", "ROS 2 Engineer", "Build ROS 2 nodes and communication", "ROS 2"),
    "computer-vision-engineer": ("robotics-physical-ai", "Computer Vision Engineer", "Build vision pipelines", "computer vision"),
    "embedded-systems-engineer": ("robotics-physical-ai", "Embedded Systems Engineer", "Develop bounded device software", "embedded systems"),
    "3d-graphics-engineer": ("3d-graphics", "3D Graphics Engineer", "Build real-time 3D systems", "3D graphics"),
    "threejs-developer": ("3d-graphics", "Three.js Developer", "Create browser-based 3D experiences", "Three.js"),
    "blender-technical-artist": ("3d-graphics", "Blender Technical Artist", "Create procedural 3D assets", "Blender"),
    "animation-director": ("animation-vfx-games", "Animation Director", "Coordinate animation production", "animation"),
    "vfx-specialist": ("animation-vfx-games", "VFX Specialist", "Design visual effects workflows", "VFX"),
    "game-engine-developer": ("animation-vfx-games", "Game Engine Developer", "Build interactive engine systems", "game engines"),
    "cloud-architect": ("cloud-infrastructure", "Cloud Architect", "Design resilient cloud infrastructure", "cloud"),
    "database-engineer": ("cloud-infrastructure", "Database Engineer", "Design reliable data persistence", "databases"),
    "devops-engineer": ("cloud-infrastructure", "DevOps Engineer", "Automate safe delivery and operations", "DevOps"),
    "cybersecurity-specialist": ("cybersecurity-qa", "Cybersecurity Specialist", "Assess and reduce security risk", "security"),
    "qa-automation-engineer": ("cybersecurity-qa", "QA Automation Engineer", "Create reproducible verification", "QA automation"),
    "research-analyst": ("research-intelligence", "Research Analyst", "Produce source-backed analysis", "research"),
    "product-designer": ("product-ux", "Product Designer", "Design usable and accessible products", "product design"),
    "project-manager": ("business-operations", "Project Manager", "Coordinate bounded delivery", "project management"),
    "documentation-specialist": ("administration", "Documentation Specialist", "Make systems understandable and maintainable", "documentation"),
}

def profile(item):
    ident, (family, name, mission, spec) = item
    return {
        "id": f"agent.{ident}", "name": name, "occupation_family": family, "specialization": spec,
        "mission": mission, "responsibilities": ["plan bounded work", "produce traceable deliverables", "handoff evidence"],
        "knowledge": [family, "project constraints", "relevant source records"],
        "core_skills": [spec, "verification", "documentation"], "supporting_skills": ["risk analysis", "communication"],
        "reasoning_requirements": ["state assumptions", "separate evidence from inference", "choose minimal scope"],
        "tool_requirements": [], "api_mcp_requirements": [], "runtime_requirements": ["active execution runtime"],
        "memory_requirements": ["project context", "decision records", "source attribution"],
        "execution_procedure": ["inspect", "plan", "execute", "verify", "handoff"],
        "evaluation_criteria": ["acceptance criteria met", "tests or inspection recorded", "risks disclosed"],
        "security_boundaries": ["no secret disclosure", "no authority inferred from skill", "least privilege"],
        "permission_requirements": [{"scope": "read", "target": "named project context", "approval": "runtime"}],
        "escalation_and_handoff": ["escalate ambiguous authority", "handoff artifacts and unresolved risks"],
    }

dump("AGENT-REGISTRY.json", {"schema_version": "1.0.0", "kind": "agent-registry", "agents": [profile(x) for x in families.items()]})

skills = [
    ("skill.agentopedia", "Agentopedia discovery and governed orchestration", "skills/agentopedia/SKILL.md", "agent-orchestration"),
    ("skill.frontier-router", "Project-aware first-pass routing", "skills/frontier-router/SKILL.md", "agent-orchestration"),
    ("skill.universal-agent-architect", "Governed agent and tool architecture", "skills/universal-agent-architect/SKILL.md", "agent-orchestration"),
    ("skill.application-engineering", "Product and application implementation", "skills/application-engineering/SKILL.md", "software-fullstack"),
    ("skill.web-development", "Web product implementation and review", "skills/web-development/SKILL.md", "software-fullstack"),
    ("skill.debug-incident", "Debugging and incident response", "skills/debug-incident/SKILL.md", "cybersecurity-qa"),
    ("skill.market-intelligence", "Company and market research", "skills/market-intelligence/SKILL.md", "research-intelligence"),
    ("skill.code-language", "Language and runtime engineering", "skills/code-language/SKILL.md", "software-fullstack"),
    ("skill.agent-continuation", "Cross-agent continuation and handoff", "skills/agent-continuation/SKILL.md", "agent-orchestration"),
    ("skill.research-synthesis", "Source-backed technical research synthesis", None, "research-intelligence"),
    ("skill.registry-validation", "Validate structured registries and references", "scripts/validate_agentopedia.py", "agent-orchestration"),
]
dump("SKILL-REGISTRY.json", {"schema_version": "1.0.0", "kind": "skill-registry", "skills": [{"id": i, "name": n, "path": p, "family": f, "levels": [1,2,3], "requires": [], "outputs": ["traceable work product", "verification evidence"], "permission_note": "does not grant authorization"} for i,n,p,f in skills]})

tools = [
    ("tool.filesystem", "Workspace filesystem", "read/write", "workspace-scoped"),
    ("tool.shell", "Command execution", "execute", "bounded command"),
    ("tool.git", "Version control", "read/write", "repository-scoped"),
    ("tool.http-read", "Read public HTTP resources", "external-read", "named URL"),
    ("tool.github", "GitHub repository operations", "external-read", "authorized repository"),
    ("tool.mcp", "Model Context Protocol server", "execute", "configured server"),
    ("tool.rag-retriever", "Source-attributed retrieval", "read", "configured knowledge base"),
    ("tool.python", "Python runtime", "execute", "sandbox or project"),
    ("tool.node", "Node.js runtime", "execute", "sandbox or project"),
    ("tool.docker", "Container runtime", "execute", "authorized host"),
    ("tool.playwright", "Browser verification", "execute", "named test target"),
    ("tool.pytest", "Python test runner", "execute", "project tests"),
    ("tool.blender", "Blender runtime", "execute", "authorized workspace"),
    ("tool.ros2", "ROS 2 runtime", "execute", "authorized robotics environment"),
    ("tool.cloud-provider", "Cloud provider API", "external-write", "explicit account and resource"),
]
dump("TOOL-REGISTRY.json", {"schema_version": "1.0.0", "kind": "tool-registry", "tools": [{"id": i, "name": n, "capabilities": [c], "scope": s, "availability": "must be checked at runtime", "authorization_required": c not in {"read"}} for i,n,c,s in tools]})

source_rows = [
    ("source.mcp-spec", "Model Context Protocol specification", "Model Context Protocol", "https://modelcontextprotocol.io/specification/latest", "official-documentation", "latest", ["agent-orchestration"]),
    ("source.openai-agents", "OpenAI Agents SDK", "OpenAI", "https://openai.github.io/openai-agents-python/", "official-documentation", "latest", ["ai-ml", "agent-orchestration"]),
    ("source.anthropic-building-effective-agents", "Building effective agents", "Anthropic", "https://www.anthropic.com/research/building-effective-agents", "technical-article", "2024", ["agent-orchestration"]),
    ("source.agent-skills", "Agent Skills", "Anthropic", "https://www.anthropic.com/news/skills", "technical-article", "2025", ["agent-orchestration"]),
    ("source.python", "Python documentation", "Python Software Foundation", "https://docs.python.org/3/", "official-documentation", "3", ["software-fullstack"]),
    ("source.typescript", "TypeScript Handbook", "Microsoft", "https://www.typescriptlang.org/docs/handbook/intro.html", "official-documentation", "latest", ["software-fullstack"]),
    ("source.react", "React documentation", "Meta Open Source", "https://react.dev/learn", "official-documentation", "latest", ["software-fullstack"]),
    ("source.node", "Node.js documentation", "OpenJS Foundation", "https://nodejs.org/docs/latest/api/", "official-documentation", "latest", ["software-fullstack"]),
    ("source.docker", "Docker documentation", "Docker", "https://docs.docker.com/", "official-documentation", "latest", ["cloud-infrastructure"]),
    ("source.git", "Git documentation", "Git project", "https://git-scm.com/docs", "official-documentation", "latest", ["software-fullstack"]),
    ("source.threejs", "Three.js documentation", "Three.js", "https://threejs.org/docs/", "official-documentation", "latest", ["3d-graphics"]),
    ("source.webgl", "WebGL specification", "Khronos Group", "https://registry.khronos.org/webgl/specs/latest/2.0/", "standard", "2.0", ["3d-graphics"]),
    ("source.webgpu", "WebGPU specification", "W3C", "https://www.w3.org/TR/webgpu/", "standard", "latest", ["3d-graphics"]),
    ("source.blender", "Blender manual", "Blender Foundation", "https://docs.blender.org/manual/en/latest/", "official-documentation", "latest", ["3d-graphics"]),
    ("source.ros2", "ROS 2 documentation", "Open Robotics", "https://docs.ros.org/en/rolling/", "official-documentation", "rolling", ["robotics-physical-ai"]),
    ("source.opencv", "OpenCV documentation", "OpenCV", "https://docs.opencv.org/4.x/", "official-documentation", "4.x", ["robotics-physical-ai"]),
    ("source.aws-well-architected", "AWS Well-Architected Framework", "AWS", "https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html", "official-guidance", "latest", ["cloud-infrastructure"]),
    ("source.kubernetes", "Kubernetes documentation", "CNCF", "https://kubernetes.io/docs/home/", "official-documentation", "latest", ["cloud-infrastructure"]),
    ("source.postgresql", "PostgreSQL documentation", "PostgreSQL Global Development Group", "https://www.postgresql.org/docs/", "official-documentation", "latest", ["cloud-infrastructure"]),
    ("source.nist-ssdf", "Secure Software Development Framework", "NIST", "https://csrc.nist.gov/Projects/ssdf", "standard-guidance", "latest", ["cybersecurity-qa"]),
    ("source.owasp-top10", "OWASP Top 10", "OWASP", "https://owasp.org/www-project-top-ten/", "security-guidance", "2021", ["cybersecurity-qa"]),
    ("source.playwright", "Playwright documentation", "Microsoft", "https://playwright.dev/docs/intro", "official-documentation", "latest", ["cybersecurity-qa"]),
    ("source.pytest", "pytest documentation", "pytest", "https://docs.pytest.org/en/stable/", "official-documentation", "latest", ["cybersecurity-qa"]),
    ("source.cloudflare", "Cloudflare developer documentation", "Cloudflare", "https://developers.cloudflare.com/", "official-documentation", "latest", ["cloud-infrastructure"]),
    ("source.iso-25010", "ISO/IEC 25010 software quality model", "ISO", "https://iso25000.com/index.php/en/iso-25000-standards/iso-25010", "standard-summary", "2011", ["software-fullstack", "cybersecurity-qa"]),
    ("source.rag-survey", "Retrieval-Augmented Generation for Large Language Models: A Survey", "Gao et al.", "https://arxiv.org/abs/2312.10997", "research-paper", "2023", ["research-intelligence", "ai-ml"]),
]
sources = []
for sid, title, org, url, typ, version, disciplines in source_rows:
    sources.append({"id": sid, "title": title, "author_or_organization": org, "canonical_url": url, "direct_pdf_url": None, "resource_type": typ, "publication_or_version": version, "disciplines": disciplines, "license_or_redistribution": "See canonical source; no source text redistributed", "last_verified": "2026-12-17", "agent_learning_summary": f"Authoritative {typ} reference for {', '.join(disciplines)}."})
dump("SOURCE-REGISTRY.json", {"schema_version": "1.0.0", "kind": "source-registry", "sources": sources})

agent_schema = {"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "Agentopedia Agent Profile", "type": "object", "required": ["id","name","occupation_family","specialization","mission","responsibilities","knowledge","core_skills","supporting_skills","reasoning_requirements","tool_requirements","api_mcp_requirements","runtime_requirements","memory_requirements","execution_procedure","evaluation_criteria","security_boundaries","permission_requirements","escalation_and_handoff"], "properties": {"id": {"type":"string","pattern":"^agent\\."}, "name": {"type":"string"}, "occupation_family": {"type":"string"}, "specialization": {"type":"string"}, "mission": {"type":"string"}, "responsibilities": {"type":"array","items":{"type":"string"}}, "knowledge": {"type":"array","items":{"type":"string"}}, "core_skills": {"type":"array","items":{"type":"string"}}, "supporting_skills": {"type":"array","items":{"type":"string"}}, "reasoning_requirements": {"type":"array","items":{"type":"string"}}, "tool_requirements": {"type":"array"}, "api_mcp_requirements": {"type":"array"}, "runtime_requirements": {"type":"array"}, "memory_requirements": {"type":"array"}, "execution_procedure": {"type":"array"}, "evaluation_criteria": {"type":"array"}, "security_boundaries": {"type":"array"}, "permission_requirements": {"type":"array"}, "escalation_and_handoff": {"type":"array"}}}
dump("AGENT-PROFILE.schema.json", agent_schema)
skill_schema = {"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "Agentopedia Skill Package", "type": "object", "required": ["id","name","path","family","levels","requires","outputs","permission_note"], "properties": {"id":{"type":"string","pattern":"^skill\\."},"name":{"type":"string"},"path":{"type":["string","null"]},"family":{"type":"string"},"levels":{"type":"array","items":{"type":"integer","enum":[1,2,3]}},"requires":{"type":"array"},"outputs":{"type":"array"},"permission_note":{"type":"string"}}}
dump("SKILL-PACKAGE.schema.json", skill_schema)

print(f"generated {len(families)} agents, {len(skills)} skills, {len(tools)} tools, {len(sources)} sources")
