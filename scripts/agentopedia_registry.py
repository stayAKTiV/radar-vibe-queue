"""Shared loader for the Agentopedia registries.

The two large registries (AGENT-REGISTRY.json, SOURCE-REGISTRY.json) are stored
in a compact columnar form: a `columns` list plus one row per record. This
module expands them back into dicts so every consumer sees the same shape.

Usage:
    from agentopedia_registry import load_agents, load_sources
"""
import json
from pathlib import Path

REG = Path(__file__).resolve().parents[1] / "agentopedia"


def _load(name):
    return json.loads((REG / name).read_text(encoding="utf-8"))


def _expand(doc, key):
    rows = doc.get(key, [])
    if doc.get("format") != "columnar":
        return rows
    cols = doc["columns"]
    return [dict(zip(cols, row)) for row in rows]


def load_agents():
    """Return agent profiles with shared defaults applied."""
    doc = _load("AGENT-REGISTRY.json")
    defaults = _load("DEFAULTS.json").get("defaults", {})
    agents = _expand(doc, "agents")
    for agent in agents:
        for key, value in defaults.items():
            agent.setdefault(key, value)
    return agents


def load_sources():
    return _expand(_load("SOURCE-REGISTRY.json"), "sources")


def load_skills():
    return _load("SKILL-REGISTRY.json")["skills"]


def load_tools():
    return _load("TOOL-REGISTRY.json")["tools"]


def load_families():
    return _load("FAMILIES.json")["families"]
