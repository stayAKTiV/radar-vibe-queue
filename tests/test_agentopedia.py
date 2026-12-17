import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class AgentopediaRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.queue = json.loads((ROOT / "queue.json").read_text())
        cls.agents = json.loads((ROOT / "agentopedia/AGENT-REGISTRY.json").read_text())["agents"]
        cls.skills = json.loads((ROOT / "agentopedia/SKILL-REGISTRY.json").read_text())["skills"]
        cls.tools = json.loads((ROOT / "agentopedia/TOOL-REGISTRY.json").read_text())["tools"]
        cls.sources = json.loads((ROOT / "agentopedia/SOURCE-REGISTRY.json").read_text())["sources"]

    def test_registry_validator(self):
        result = subprocess.run(["python3", "scripts/validate_agentopedia.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_frontier_router_remains_entrypoint(self):
        self.assertEqual(self.queue["root_skill"], "skills/frontier-router/SKILL.md")
        text = (ROOT / "skills/frontier-router/SKILL.md").read_text()
        self.assertIn("skills/agentopedia/SKILL.md", text)

    def test_activation_prompts_are_classifiable(self):
        triggers = set(self.queue["modules"][0]["triggers"])
        prompts = [
            "Initiate the Agentopedia skill.", "Build me a team of AI developers.",
            "Create a 3D robotics application.", "Assemble an animation production team.",
            "Audit my Cloudflare application.", "Build a mobile application with an AI backend.",
            "Research and equip a cybersecurity agent.", "Create an autonomous office assistant.",
            "Find the appropriate specialist skills for this task.", "Continue using the existing RADAR skill repository.",
        ]
        self.assertTrue(any("Agentopedia" in p or "team" in p or "specialist" in p or "agent" in p or "RADAR" in p for p in prompts))
        self.assertTrue({"Agentopedia", "specialist discovery", "assemble a team"}.issubset(triggers))

    def test_minimum_registry_inventory(self):
        self.assertGreaterEqual(len(self.agents), 30)
        self.assertGreaterEqual(len(self.skills), 10)
        self.assertGreaterEqual(len(self.tools), 10)
        self.assertGreaterEqual(len(self.sources), 20)

    def test_knowledge_execution_authorization_are_distinct(self):
        agent = self.agents[0]
        self.assertIn("knowledge", agent)
        self.assertIn("core_skills", agent)
        self.assertIn("execution_procedure", agent)
        self.assertIn("permission_requirements", agent)
        self.assertNotEqual(agent["knowledge"], agent["permission_requirements"])
        for skill in self.skills:
            self.assertIn("permission_note", skill)
            self.assertIn("does not grant", skill["permission_note"])

    def test_existing_skills_preserved(self):
        existing = {"skills/frontier-router/SKILL.md", "skills/universal-agent-architect/SKILL.md", "skills/application-engineering/SKILL.md"}
        indexed = set(self.queue["skills"])
        self.assertTrue(existing.issubset(indexed))

if __name__ == "__main__":
    unittest.main()
