#!/usr/bin/env python3
"""Validate the Agentopedia registries, schemas and cross-references.

Dependency-free: implements the JSON Schema subset used by the two schemas in
agentopedia/ (type, required, properties, additionalProperties, items, enum,
pattern, minLength, minItems, maxItems).

Usage:
    python3 scripts/validate_agentopedia.py
    python3 scripts/validate_agentopedia.py --network   # also request every source URL
"""
import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "agentopedia"
sys.path.insert(0, str(ROOT / "scripts"))
import agentopedia_registry as REGISTRY  # noqa: E402

errors = []
warnings = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def load(name):
    path = REG / name
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        err(f"{name}: cannot load: {exc}")
        return {}


# --------------------------------------------------------------------------
# Minimal JSON Schema validator (the subset the schemas use)
# --------------------------------------------------------------------------
def _type_ok(value, expected):
    if isinstance(expected, list):
        return any(_type_ok(value, e) for e in expected)
    return {
        "object": isinstance(value, dict),
        "array": isinstance(value, list),
        "string": isinstance(value, str),
        "integer": isinstance(value, int) and not isinstance(value, bool),
        "number": isinstance(value, (int, float)) and not isinstance(value, bool),
        "boolean": isinstance(value, bool),
        "null": value is None,
    }.get(expected, True)


def validate_schema(value, schema, path, out):
    if "type" in schema and not _type_ok(value, schema["type"]):
        out.append(f"{path}: expected type {schema['type']}, got {type(value).__name__}")
        return
    if "enum" in schema and value not in schema["enum"]:
        out.append(f"{path}: {value!r} not in enum {schema['enum']}")
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            out.append(f"{path}: shorter than {schema['minLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            out.append(f"{path}: does not match {schema['pattern']}")
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            out.append(f"{path}: fewer than {schema['minItems']} items")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            out.append(f"{path}: more than {schema['maxItems']} items")
        if "items" in schema:
            for i, item in enumerate(value):
                validate_schema(item, schema["items"], f"{path}[{i}]", out)
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                out.append(f"{path}: missing required field '{key}'")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in value:
                if key not in props:
                    out.append(f"{path}: unexpected field '{key}'")
        for key, sub in props.items():
            if key in value:
                validate_schema(value[key], sub, f"{path}.{key}", out)


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------
def check_unique(rows, label):
    seen = {}
    for row in rows:
        ident = row.get("id")
        if not ident:
            err(f"{label}: entry without id")
            continue
        if ident in seen:
            err(f"{label}: duplicate id {ident}")
        seen[ident] = row
    return seen


def apply_defaults(agents):
    """Fill omitted profile fields from agentopedia/DEFAULTS.json."""
    defaults = load("DEFAULTS.json").get("defaults", {})
    for agent in agents:
        for key, value in defaults.items():
            agent.setdefault(key, value)
    return agents


def check_agents(agents, tools, skills, sources):
    schema = load("AGENT-PROFILE.schema.json")
    tool_ids = {t["id"]: t for t in tools}
    skill_ids = {s["id"] for s in skills}
    source_ids = {s["id"] for s in sources}
    for agent in agents:
        aid = agent.get("id", "?")
        out = []
        validate_schema(agent, schema, aid, out)
        for e in out:
            err(e)
        # tool references and capability match
        for req in agent.get("tool_requirements", []):
            tool = tool_ids.get(req.get("tool"))
            if not tool:
                err(f"{aid}: unknown tool {req.get('tool')}")
                continue
            if req.get("capability") not in tool.get("capabilities", []):
                err(f"{aid}: tool {req['tool']} does not declare capability {req.get('capability')}")
        # skill references
        for sid in agent.get("core_skills", []):
            if sid.startswith("skill.") and sid not in skill_ids:
                err(f"{aid}: unknown core skill {sid}")
        for sid in agent.get("supporting_skills", []):
            if sid.startswith("skill.") and sid not in skill_ids:
                err(f"{aid}: unknown supporting skill {sid}")
        # a skill must not be both core and supporting
        overlap = set(agent.get("core_skills", [])) & set(agent.get("supporting_skills", []))
        if overlap:
            err(f"{aid}: skill listed as both core and supporting: {sorted(overlap)}")
        # source references
        for sid in agent.get("source_ids", []):
            if sid not in source_ids:
                err(f"{aid}: unknown source {sid}")
        # permission definitions must be explicit and non-wildcard
        perms = agent.get("permission_requirements", [])
        if not perms:
            err(f"{aid}: no permission definition")
        for p in perms:
            if "*" in p.get("target", ""):
                err(f"{aid}: wildcard permission target is not allowed")
        # evaluation requirements must be checkable, not a slogan
        ev = agent.get("evaluation_criteria", [])
        if len(ev) < 2:
            err(f"{aid}: incomplete evaluation requirements (need at least 2 criteria)")
        for c in ev:
            if len(c.split()) < 4:
                err(f"{aid}: evaluation criterion too vague: {c!r}")
        # the four dimensions must be distinct fields
        for field in ("knowledge", "core_skills", "execution_procedure", "permission_requirements"):
            if not agent.get(field):
                err(f"{aid}: missing dimension {field}")
        if agent.get("knowledge") == agent.get("permission_requirements"):
            err(f"{aid}: knowledge and permission must not be the same field")


def check_skills(skills, sources):
    schema = load("SKILL-PACKAGE.schema.json")
    source_ids = {s["id"] for s in sources}
    ids = {s["id"] for s in skills}
    for skill in skills:
        sid = skill.get("id", "?")
        out = []
        validate_schema(skill, schema, sid, out)
        for e in out:
            err(e)
        path = skill.get("path")
        if path and not (ROOT / path).exists():
            err(f"{sid}: path does not exist: {path}")
        if path and path.endswith("SKILL.md") and (ROOT / path).exists():
            text = (ROOT / path).read_text(encoding="utf-8")
            if not text.startswith("---"):
                err(f"{sid}: {path} has no YAML frontmatter")
            if f"name: {sid.split('.', 1)[1]}" not in text:
                err(f"{sid}: frontmatter name does not match registry id")
        for req in skill.get("requires", []):
            if req not in ids:
                err(f"{sid}: requires unknown skill {req}")
            if req == sid:
                err(f"{sid}: requires itself")
        for src in skill.get("source_ids", []):
            if src not in source_ids:
                err(f"{sid}: unknown source {src}")
        if "does not grant" not in skill.get("permission_note", ""):
            err(f"{sid}: permission_note must state that the skill does not grant authorization")


def check_tools(tools):
    for tool in tools:
        if not tool.get("capabilities"):
            err(f"{tool.get('id')}: no capabilities")
        if not tool.get("scope"):
            err(f"{tool.get('id')}: no scope")
        if tool.get("authorization_required") is not any(c != "read" for c in tool.get("capabilities", [])):
            err(f"{tool.get('id')}: authorization_required inconsistent with capabilities")


def check_sources(sources, network):
    for s in sources:
        sid = s.get("id", "?")
        url = s.get("canonical_url", "")
        if not url.startswith("https://"):
            err(f"{sid}: canonical_url must be https")
        pdf = s.get("direct_pdf_url")
        if pdf is not None:
            if not pdf.lower().endswith(".pdf"):
                err(f"{sid}: direct_pdf_url is not a .pdf URL")
            if not pdf.startswith("https://"):
                err(f"{sid}: direct_pdf_url must be https")
        if not s.get("last_verified"):
            err(f"{sid}: missing last_verified")
        if not s.get("agent_learning_summary") or len(s["agent_learning_summary"]) < 20:
            err(f"{sid}: agent_learning_summary is too thin")
        if not s.get("disciplines"):
            err(f"{sid}: no discipline")
        if network:
            for field in ("canonical_url", "direct_pdf_url"):
                target = s.get(field)
                if not target:
                    continue
                try:
                    req = urllib.request.Request(
                        target, method="GET", headers={"User-Agent": "agentopedia-validator/2.0"}
                    )
                    with urllib.request.urlopen(req, timeout=15) as resp:
                        if resp.status >= 400:
                            err(f"{sid}: {field} returned HTTP {resp.status}")
                        if field == "direct_pdf_url" and "pdf" not in resp.headers.get("Content-Type", ""):
                            err(f"{sid}: direct_pdf_url did not return a PDF content type")
                except Exception as exc:  # noqa: BLE001
                    warn(f"{sid}: {field} check failed: {exc}")


def check_repo_integrity(agents, skills, sources):
    """Protect the pre-existing repository: manifest, skills and queues must stay consistent."""
    queue = json.loads((ROOT / "queue.json").read_text(encoding="utf-8"))
    for path in queue.get("skills", []):
        if not (ROOT / path).exists():
            err(f"queue.json: skill path missing: {path}")
    for module in queue.get("modules", []):
        if not (ROOT / module["file"]).exists():
            err(f"queue.json: module file missing: {module['file']}")
        if not (ROOT / module["skill"]).exists():
            err(f"queue.json: module skill missing: {module['skill']}")
    ids = [m["id"] for m in queue.get("modules", [])]
    if len(ids) != len(set(ids)):
        err("queue.json: duplicate module id")
    if queue.get("root_skill") != "skills/frontier-router/SKILL.md":
        err("queue.json: root_skill must remain skills/frontier-router/SKILL.md")
    # every skill directory on disk must be registered in the skill registry
    registered = {s["path"] for s in skills if s.get("path")}
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        rel = str(skill_md.relative_to(ROOT))
        if rel not in registered:
            err(f"skills: {rel} exists on disk but is not in SKILL-REGISTRY.json")
    # every agent family must exist in the ontology
    ontology = (REG / "ONTOLOGY.md").read_text(encoding="utf-8")
    for agent in agents:
        if f"`{agent['occupation_family']}`" not in ontology:
            err(f"{agent['id']}: family {agent['occupation_family']} missing from ONTOLOGY.md")
    # every source must appear in the research index
    index = (ROOT / "docs/research/agentopedia-research-index.md").read_text(encoding="utf-8")
    for s in sources:
        if s["id"] not in index:
            err(f"{s['id']}: missing from docs/research/agentopedia-research-index.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--network", action="store_true", help="also request every source URL")
    args = ap.parse_args()

    families = load("FAMILIES.json").get("families", [])
    agents = REGISTRY.load_agents()
    skills = load("SKILL-REGISTRY.json").get("skills", [])
    tools = load("TOOL-REGISTRY.json").get("tools", [])
    sources = REGISTRY.load_sources()

    check_unique(families, "families")
    check_unique(agents, "agents")
    check_unique(skills, "skills")
    check_unique(tools, "tools")
    check_unique(sources, "sources")

    family_ids = {f["id"] for f in families}
    for agent in agents:
        if agent.get("occupation_family") not in family_ids:
            err(f"{agent.get('id')}: occupation_family {agent.get('occupation_family')} not in FAMILIES.json")
    check_agents(agents, tools, skills, sources)
    check_skills(skills, sources)
    check_tools(tools)
    check_sources(sources, args.network)
    check_repo_integrity(agents, skills, sources)

    for w in warnings:
        print(f"warning: {w}")
    if errors:
        print("Agentopedia validation failed:")
        for e in errors:
            print(f"- {e}")
        return 1
    print(
        f"Agentopedia validation passed: {len(agents)} agents, {len(skills)} skills, "
        f"{len(tools)} tools, {len(sources)} sources"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
