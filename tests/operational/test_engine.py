import json
import unittest
from pathlib import Path

from agentopedia.runtime import (
    RoutePipeline,
    classify_task,
    discover_specialists,
    permission_gate,
    resolve_capabilities,
)

ROOT = Path(__file__).resolve().parents[2]


class OperationalEngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixtures = json.loads((ROOT / "tests/fixtures/agentopedia_routes.json").read_text())["cases"]

    def test_single_domain_classification(self):
        result = classify_task("Research Python testing practices")
        self.assertEqual(result["primary_domain"], "qa")
        self.assertEqual(result["secondary_domains"], [])
        self.assertEqual(result["task_type"], "advisory")
        self.assertFalse(result["execution_requested"])

    def test_multi_domain_classification(self):
        result = classify_task("Build a 3D robotics application with computer vision")
        self.assertEqual(result["primary_domain"], "software-engineering")
        self.assertTrue({"robotics", "3d-animation", "computer-vision"}.issubset(set(result["secondary_domains"])))
        self.assertEqual(result["task_type"], "execution")
        self.assertEqual(result["risk_level"], "medium")

    def test_classification_is_deterministic(self):
        task = "Create a mobile application with an AI backend"
        self.assertEqual(classify_task(task), classify_task(task))

    def test_discovery_is_ranked_and_explainable(self):
        classification = classify_task("Create a 3D robotics application")
        first = discover_specialists(classification)
        second = discover_specialists(classification)
        self.assertEqual(first, second)
        self.assertTrue(first)
        self.assertTrue(all(row["score"] > 0 and row["reasons"] for row in first))
        self.assertTrue(all(row["match_type"] in {"exact", "partial"} for row in first))

    def test_missing_capabilities_are_explicit(self):
        result = resolve_capabilities(["agent.missing"], ["skill.missing"], ["tool.missing"], runtime_available=False)
        kinds = {error["kind"] for error in result["errors"]}
        self.assertEqual(kinds, {"missing_agent", "missing_skill", "missing_tool", "runtime_unavailable"})
        self.assertFalse(result["ready"])

    def test_read_only_permission_gate(self):
        result = permission_gate(classify_task("Audit my Cloudflare application"))
        self.assertEqual(result["status"], "awaiting_authorization")
        self.assertEqual(result["action_class"], "read-only")
        self.assertEqual(result["requested"][0]["scope"], "external-read")

    def test_write_permission_gate_waits_for_authorization(self):
        result = permission_gate(classify_task("Build a mobile application"))
        self.assertEqual(result["status"], "awaiting_authorization")
        self.assertTrue(result["requested"])
        self.assertFalse(result["granted"])

    def test_pipeline_does_not_fabricate_execution(self):
        result = RoutePipeline().route("Build a mobile application", execute=True)
        self.assertEqual(result["status"], "awaiting_authorization")
        self.assertEqual(result["execution"]["runtime_id"], None)
        self.assertIn("Authorization gate not satisfied", result["execution"]["errors"])

    def test_pipeline_advisory_route_is_planned(self):
        result = RoutePipeline().route("Find the appropriate specialist skills for this task.")
        self.assertEqual(result["status"], "planned")
        self.assertEqual(result["execution"]["status"], "not_requested")
        self.assertTrue(result["execution_plan"]["lead"])
        self.assertEqual(result["verification"]["status"], "not_run")

    def test_all_ten_fixtures_have_operational_routes(self):
        for fixture in self.fixtures:
            result = RoutePipeline().route(fixture["prompt"])
            self.assertIsNotNone(result["classification"], fixture["id"])
            self.assertIsNotNone(result["execution_plan"]["lead"], fixture["id"])
            self.assertTrue(result["capabilities"]["skills"], fixture["id"])
            self.assertIn(result["permission"]["status"], {"not_required", "awaiting_authorization"}, fixture["id"])


if __name__ == "__main__":
    unittest.main()
