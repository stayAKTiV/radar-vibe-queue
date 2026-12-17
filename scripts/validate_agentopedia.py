#!/usr/bin/env python3
"""Validate Agentopedia data without third-party dependencies."""
import argparse, json, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "agentopedia"
errors = []

def load(name):
    try:
        return json.loads((REG / name).read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{name}: cannot load: {exc}")
        return {}

def unique(rows, label):
    ids = [r.get("id") for r in rows]
    for ident in set(ids):
        if ids.count(ident) > 1: errors.append(f"{label}: duplicate id {ident}")
    if any(not x for x in ids): errors.append(f"{label}: missing id")

def required(rows, fields, label):
    for row in rows:
        missing = [f for f in fields if f not in row or row[f] in (None, "")]
        if missing: errors.append(f"{label}/{row.get('id','?')}: missing {', '.join(missing)}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--network", action="store_true", help="check canonical source URLs")
    args = ap.parse_args()
    agents = load("AGENT-REGISTRY.json").get("agents", [])
    skills = load("SKILL-REGISTRY.json").get("skills", [])
    tools = load("TOOL-REGISTRY.json").get("tools", [])
    sources = load("SOURCE-REGISTRY.json").get("sources", [])
    unique(agents, "agents"); unique(skills, "skills"); unique(tools, "tools"); unique(sources, "sources")
    required(agents, ["id","name","occupation_family","specialization","mission","responsibilities","knowledge","core_skills","supporting_skills","reasoning_requirements","tool_requirements","api_mcp_requirements","runtime_requirements","memory_requirements","execution_procedure","evaluation_criteria","security_boundaries","permission_requirements","escalation_and_handoff"], "agents")
    required(skills, ["id","name","family","levels","outputs","permission_note"], "skills")
    required(tools, ["id","name","capabilities","scope","availability","authorization_required"], "tools")
    required(sources, ["id","title","author_or_organization","canonical_url","resource_type","publication_or_version","disciplines","license_or_redistribution","last_verified","agent_learning_summary"], "sources")
    for row in skills:
        if row.get("path") and not (ROOT / row["path"]).exists(): errors.append(f"skills/{row['id']}: missing path {row['path']}")
        if set(row.get("levels", [])) != {1,2,3}: errors.append(f"skills/{row['id']}: progressive disclosure levels must be 1,2,3")
    for row in sources:
        if row.get("direct_pdf_url") and not row["direct_pdf_url"].lower().endswith(".pdf"): errors.append(f"sources/{row['id']}: direct_pdf_url is not a PDF URL")
        if not row.get("canonical_url", "").startswith("https://"): errors.append(f"sources/{row['id']}: canonical URL must use HTTPS")
        if args.network:
            try:
                req = urllib.request.Request(row["canonical_url"], method="HEAD", headers={"User-Agent":"agentopedia-validator/1.0"})
                with urllib.request.urlopen(req, timeout=10) as response:
                    if response.status >= 400: errors.append(f"sources/{row['id']}: HTTP {response.status}")
            except Exception as exc: errors.append(f"sources/{row['id']}: URL check failed: {exc}")
    if errors:
        print("Agentopedia validation failed:")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"Agentopedia validation passed: {len(agents)} agents, {len(skills)} skills, {len(tools)} tools, {len(sources)} sources")
    return 0

if __name__ == "__main__": sys.exit(main())
