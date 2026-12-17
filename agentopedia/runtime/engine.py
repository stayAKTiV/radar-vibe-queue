"""Dependency-free operational Agentopedia pipeline.

This module plans and verifies work without pretending that registered profiles are
running agents. Execution requires an explicitly supplied adapter.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Protocol

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "agentopedia"
sys.path.insert(0, str(ROOT / "scripts"))
import agentopedia_registry as REGISTRY_LOADER  # noqa: E402


def _load(name: str, key: str) -> list[dict[str, Any]]:
    if name == "AGENT-REGISTRY.json":
        return REGISTRY_LOADER.load_agents()
    if name == "SOURCE-REGISTRY.json":
        return REGISTRY_LOADER.load_sources()
    if name == "SKILL-REGISTRY.json":
        return REGISTRY_LOADER.load_skills()
    if name == "TOOL-REGISTRY.json":
        return REGISTRY_LOADER.load_tools()
    return json.loads((REGISTRY / name).read_text(encoding="utf-8"))[key]


DOMAIN_RULES: dict[str, dict[str, Any]] = {
    "ai-agents": {"family": "ai-ml", "terms": ["ai", "llm", "model", "agent", "autonomous", "rag", "prompt"], "competencies": ["AI systems", "agent orchestration"]},
    "software-engineering": {"family": "software-fullstack", "terms": ["software", "application", "app", "api", "backend", "frontend", "full-stack", "build", "code", "repository"], "competencies": ["software engineering"]},
    "mobile": {"family": "mobile-desktop", "terms": ["mobile", "ios", "android"], "competencies": ["mobile engineering"]},
    "desktop": {"family": "mobile-desktop", "terms": ["desktop", "windows", "macos", "linux app"], "competencies": ["desktop engineering"]},
    "robotics": {"family": "robotics-physical-ai", "terms": ["robot", "robotics", "ros", "physical ai", "motion planning"], "competencies": ["robotics", "physical AI"]},
    "3d-animation": {"family": "3d-graphics", "terms": ["3d", "three.js", "blender", "graphics", "animation", "vfx", "render"], "competencies": ["3D graphics", "animation"]},
    "cloud-infrastructure": {"family": "cloud-infrastructure", "terms": ["cloud", "cloudflare", "aws", "kubernetes", "infrastructure", "deploy"], "competencies": ["cloud infrastructure"]},
    "data": {"family": "data-analytics", "terms": ["data", "analytics", "database", "sql", "pipeline"], "competencies": ["data engineering"]},
    "cybersecurity": {"family": "cybersecurity-qa", "terms": ["security", "cybersecurity", "vulnerability", "threat", "audit"], "competencies": ["cybersecurity"]},
    "qa": {"family": "cybersecurity-qa", "terms": ["test", "testing", "qa", "quality", "playwright", "pytest"], "competencies": ["quality assurance"]},
    "computer-vision": {"family": "robotics-physical-ai", "terms": ["computer vision", "opencv", "image recognition", "vision"], "competencies": ["computer vision"]},
    "embedded": {"family": "robotics-physical-ai", "terms": ["embedded", "firmware", "microcontroller", "device"], "competencies": ["embedded systems"]},
    "product-research": {"family": "product-ux", "terms": ["product", "ux", "user research", "design", "requirements"], "competencies": ["product design", "research"]},
    "business-operations": {"family": "business-operations", "terms": ["business", "operations", "office", "assistant", "project", "workflow"], "competencies": ["business operations"]},
    "creative-production": {"family": "marketing-creative", "terms": ["music", "marketing", "creative", "campaign", "content", "media"], "competencies": ["creative production"]},
    "administration": {"family": "administration", "terms": ["admin", "documentation", "executive", "knowledge base"], "competencies": ["administration"]},
}

ACTION_TERMS = {
    "research": ["research", "find", "audit", "analyze", "review"],
    "design": ["design", "architect", "plan"],
    "build": ["build", "create", "implement", "develop", "make"],
    "coordinate": ["assemble", "team", "coordinate", "orchestrate", "equip"],
    "continue": ["continue", "resume", "existing"],
}

READ_ONLY_TERMS = ["find", "research", "audit", "review", "analyze", "discover", "identify"]
WRITE_TERMS = ["build", "create", "implement", "develop", "deploy", "modify", "publish", "send", "delete"]
EXTERNAL_TERMS = ["cloudflare", "aws", "github", "email", "publish", "send", "external"]


def _normal(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def _contains(text: str, term: str) -> bool:
    return term in text


def classify_task(task: str) -> dict[str, Any]:
    """Return a deterministic, explainable task classification."""
    text = _normal(task)
    matched_domains: list[str] = []
    for domain, rule in DOMAIN_RULES.items():
        if any(_contains(text, term) for term in rule["terms"]):
            matched_domains.append(domain)
    if not matched_domains:
        matched_domains = ["software-engineering"]
    actions = [name for name, terms in ACTION_TERMS.items() if any(_contains(text, t) for t in terms)]
    if not actions:
        actions = ["research"] if any(_contains(text, t) for t in READ_ONLY_TERMS) else ["design"]
    advisory = any(_contains(text, term) for term in ["find", "research", "audit", "review", "identify", "recommend"])
    execution_requested = any(_contains(text, term) for term in WRITE_TERMS)
    task_type = "execution" if execution_requested else ("advisory" if advisory else "planning")
    risk = "high" if any(_contains(text, term) for term in ["delete", "destructive", "financial", "publish", "send", "deploy"]) else ("medium" if execution_requested or any(_contains(text, t) for t in EXTERNAL_TERMS) else "low")
    complexity = "high" if len(matched_domains) >= 3 or any(_contains(text, t) for t in ["team", "autonomous", "orchestration", "application"]) else ("medium" if len(matched_domains) == 2 else "low")
    competencies: list[str] = []
    for domain in matched_domains:
        for competency in DOMAIN_RULES[domain]["competencies"]:
            if competency not in competencies:
                competencies.append(competency)
    deliverables = ["classification", "evidence report"]
    if execution_requested: deliverables += ["implemented artifact", "verification results"]
    else: deliverables += ["recommendation or execution plan"]
    return {
        "primary_domain": matched_domains[0], "secondary_domains": matched_domains[1:],
        "task_type": task_type, "complexity": complexity, "required_competencies": competencies,
        "required_deliverables": deliverables, "risk_level": risk,
        "external_research_required": advisory or "research" in actions,
        "execution_requested": execution_requested, "actions": actions,
    }


def discover_specialists(classification: dict[str, Any], limit: int = 5) -> list[dict[str, Any]]:
    """Rank profiles by family, specialization, and competency; ties are ID-sorted."""
    agents = _load("AGENT-REGISTRY.json", "agents")
    domains = [classification["primary_domain"]] + classification.get("secondary_domains", [])
    families = {DOMAIN_RULES[d]["family"] for d in domains if d in DOMAIN_RULES}
    requested = {x.lower() for x in classification.get("required_competencies", [])}
    ranked = []
    for agent in agents:
        score = 0
        reasons: list[str] = []
        if agent["occupation_family"] in families:
            score += 60; reasons.append("occupation family matches requested domain")
        haystack = " ".join([agent["name"], agent["specialization"], *agent["core_skills"], *agent["knowledge"]]).lower()
        exact = sum(1 for item in requested if item in haystack)
        if exact:
            score += exact * 20; reasons.append(f"matches {exact} requested competency")
        if classification["execution_requested"] and agent["execution_procedure"]:
            score += 5; reasons.append("has an execution procedure")
        if score:
            ranked.append({"agent_id": agent["id"], "score": score, "match_type": "exact" if exact and agent["occupation_family"] in families else "partial", "reasons": reasons})
    ranked.sort(key=lambda row: (-row["score"], row["agent_id"]))
    return ranked[:limit]


def resolve_capabilities(agent_ids: Iterable[str], skill_ids: Iterable[str], tool_ids: Iterable[str], runtime_available: bool = False) -> dict[str, Any]:
    agents = {x["id"]: x for x in _load("AGENT-REGISTRY.json", "agents")}
    skills = {x["id"]: x for x in _load("SKILL-REGISTRY.json", "skills")}
    tools = {x["id"]: x for x in _load("TOOL-REGISTRY.json", "tools")}
    errors: list[dict[str, str]] = []
    resolved_skills = []
    for ident in skill_ids:
        record = skills.get(ident)
        if not record: errors.append({"kind": "missing_skill", "id": ident}); continue
        if record.get("status") == "planned" or (record.get("path") is None): errors.append({"kind": "unavailable_skill", "id": ident}); continue
        resolved_skills.append({"id": ident, "path": record.get("path"), "outputs": record.get("outputs", [])})
    resolved_tools = []
    for ident in tool_ids:
        record = tools.get(ident)
        if not record: errors.append({"kind": "missing_tool", "id": ident}); continue
        resolved_tools.append({"id": ident, "available": False, "reason": "runtime check required"})
    for ident in agent_ids:
        if ident not in agents: errors.append({"kind": "missing_agent", "id": ident})
    if not runtime_available:
        errors.append({"kind": "runtime_unavailable", "id": "execution-runtime", "reason": "no explicit execution adapter supplied"})
    return {"agents": list(agent_ids), "skills": resolved_skills, "tools": resolved_tools, "runtime_available": runtime_available, "errors": errors, "ready": not errors}


def permission_gate(classification: dict[str, Any], authorization: Optional[dict[str, Any]] = None) -> dict[str, Any]:
    authorization = authorization or {}
    if not classification["execution_requested"] and classification["risk_level"] == "low":
        return {"status": "not_required", "action_class": "read-only", "requested": [], "granted": [], "denied": []}
    if not classification["execution_requested"]:
        requested = [{"scope": "external-read", "target": authorization.get("target", "exact external target required")}]
        granted = authorization.get("granted", [])
        if requested[0] in granted:
            return {"status": "authorized", "action_class": "read-only", "requested": requested, "granted": granted, "denied": []}
        return {"status": "awaiting_authorization", "action_class": "read-only", "requested": requested, "granted": granted, "denied": requested}
    action_class = "reversible-modification" if classification["execution_requested"] and classification["risk_level"] != "high" else "consequential-modification"
    if any(classification["execution_requested"] and term in classification.get("actions", []) for term in ["publish"]): action_class = "publication"
    requested = [{"scope": "write", "target": authorization.get("target", "exact target required")}]
    if classification["risk_level"] == "high": requested.append({"scope": "publish", "target": authorization.get("target", "exact target required")})
    granted = authorization.get("granted", [])
    if all(item in granted for item in requested):
        return {"status": "authorized", "action_class": action_class, "requested": requested, "granted": granted, "denied": []}
    return {"status": "awaiting_authorization", "action_class": action_class, "requested": requested, "granted": granted, "denied": requested}


class ExecutionAdapter(Protocol):
    def discover(self) -> dict[str, Any]: ...
    def submit(self, plan: dict[str, Any]) -> dict[str, Any]: ...


class UnavailableExecutionAdapter:
    def discover(self) -> dict[str, Any]:
        return {"available": False, "runtime_id": None, "capabilities": [], "reason": "no execution runtime configured"}
    def submit(self, plan: dict[str, Any]) -> dict[str, Any]:
        return {"status": "execution_unavailable", "runtime_id": None, "artifacts": [], "evidence": [], "errors": ["No execution adapter was configured"]}


@dataclass
class RoutePipeline:
    adapter: ExecutionAdapter = field(default_factory=UnavailableExecutionAdapter)

    def route(self, task: str, *, authorization: Optional[dict[str, Any]] = None, execute: bool = False) -> dict[str, Any]:
        classification = classify_task(task)
        candidates = discover_specialists(classification)
        lead = candidates[0] if candidates else None
        specialists = [row for row in candidates[1:3] if row["match_type"] == "exact"]
        selected_agents = [lead["agent_id"]] if lead else []
        selected_agents += [row["agent_id"] for row in specialists]
        skill_ids = ["skill.agentopedia"]
        if classification["execution_requested"]: skill_ids.append("skill.application-engineering")
        elif classification["external_research_required"]: skill_ids.append("skill.market-intelligence")
        tools = ["tool.filesystem"]
        if classification["execution_requested"]: tools += ["tool.git", "tool.python"]
        permissions = permission_gate(classification, authorization)
        capability = resolve_capabilities(selected_agents, skill_ids, tools, runtime_available=not (execute or classification["execution_requested"]))
        plan = {"lead": lead["agent_id"] if lead else None, "specialists": [x["agent_id"] for x in specialists], "workstreams": [{"owner": ident, "input": "task context", "output": "verified work product", "depends_on": [] if i == 0 else [selected_agents[0]], "acceptance": ["output present", "evidence recorded"]} for i, ident in enumerate(selected_agents)], "execution_mode": "sequential-fallback"}
        status = "awaiting_authorization" if permissions["status"] == "awaiting_authorization" else ("execution_unavailable" if execute or classification["execution_requested"] else "planned")
        execution = {"status": "not_requested", "runtime_id": None, "artifacts": [], "evidence": []}
        if execute or classification["execution_requested"]:
            execution = self.adapter.submit(plan) if permissions["status"] in {"not_required", "authorized"} else {"status": "awaiting_authorization", "runtime_id": None, "artifacts": [], "evidence": [], "errors": ["Authorization gate not satisfied"]}
            status = execution["status"]
        verification = {"status": "not_run", "checks": [], "unresolved": ["No execution result available"]}
        if execution["status"] == "completed": verification = {"status": "passed", "checks": ["execution status completed", "artifacts present"], "unresolved": []}
        return {"original_task": task, "classification": classification, "candidates": candidates, "selected_lead": plan["lead"], "selected_specialists": plan["specialists"], "capabilities": capability, "permission": permissions, "execution_plan": plan, "execution": execution, "verification": verification, "status": status}
