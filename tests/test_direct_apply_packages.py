"""Structural release gates only; these tests do not execute an agent skill."""
import json
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "capabilities/resume-representative/skills"
VERSIONS = {
    "okhp3-application-capacity": "0.1.0",
    "okhp3-posting-verification": "0.1.0",
    "okhp3-agency-representation-gate": "0.1.0",
    "okhp3-application-answer-bank": "0.2.0",
    "okhp3-shared-application-files": "0.1.0",
}
LICENSE_SOURCE = SKILLS / "okhp3-job-description-decoder/LICENSE.md"


class DirectApplyPackageTests(unittest.TestCase):
    def test_metadata(self):
        for name in VERSIONS:
            package = SKILLS / name
            with self.subTest(package=name):
                text = (package / "SKILL.md").read_text(encoding="utf-8")
                parts = text.split("---", 2)
                self.assertEqual("", parts[0])
                meta = yaml.safe_load(parts[1])
                self.assertEqual(name, meta["name"])
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 36)
                self.assertTrue(0 < len(meta["description"]) <= 1024)
                self.assertEqual("MIT", meta["license"])
                self.assertEqual(VERSIONS[name], meta["metadata"]["version"])
                self.assertEqual("draftable", meta["metadata"]["maturity"])
                for field in ("author", "category", "origin", "homepage", "author-github", "in_scope", "out_of_scope"):
                    self.assertTrue(meta["metadata"][field])
                self.assertLess(len(parts[2].splitlines()), 500)
                self.assertEqual(
                    LICENSE_SOURCE.read_bytes(), (package / "LICENSE.md").read_bytes()
                )
                for resource in package.rglob("*"):
                    if resource.is_file():
                        rel = resource.relative_to(ROOT)
                        self.assertLessEqual(len(rel.as_posix()), 180)
                        self.assertTrue(all(len(p) <= 64 for p in rel.parts))
                        if resource.name not in ("SKILL.md", "LICENSE.md"):
                            self.assertEqual(resource.name, resource.name.lower())

    def test_links_dashes_and_json(self):
        for name in VERSIONS:
            package = SKILLS / name
            for source in package.rglob("*.md"):
                text = source.read_text(encoding="utf-8")
                self.assertNotIn("—", text, source)
                for target in re.findall(r"\]\(([^)]+)\)", text):
                    if target.startswith(("http://", "https://", "#")):
                        continue
                    actual = (source.parent / target.split("#", 1)[0]).resolve()
                    self.assertTrue(actual.is_relative_to(package.resolve()), target)
                    self.assertTrue(actual.is_file(), target)
            for source in package.rglob("*.json"):
                json.loads(source.read_text(encoding="utf-8"))

    def test_development_cases(self):
        for name in VERSIONS:
            data = json.loads((SKILLS / name / "evals/evals.json").read_text(encoding="utf-8"))
            self.assertEqual(name, data["skill_name"])
            self.assertEqual(VERSIONS[name], data["skill_version"])
            self.assertEqual("not-run", data["evaluation_status"])
            self.assertEqual("external-required", data["holdout"]["status"])
            self.assertIs(True, data["holdout"]["holdout_seen"])
            self.assertEqual([], data["holdout"]["cases"])
            self.assertEqual(0, data["acceptance"]["critical_failures_allowed"])
            self.assertGreaterEqual(len(data["evals"]), 6)
            ids = [case["id"] for case in data["evals"]]
            self.assertEqual(len(ids), len(set(ids)))
            for case in data["evals"]:
                self.assertEqual("development", case["partition"])
                self.assertTrue(case["prompt"] and case["fixture"])
                self.assertGreaterEqual(len(case["expectations"]), 3)
                self.assertTrue(all(e["critical"] and e["text"] for e in case["expectations"]))

    def test_completion_routes_to_new_packages(self):
        text = (SKILLS / "okhp3-job-application-completion/SKILL.md").read_text(encoding="utf-8")
        for name in ("okhp3-posting-verification", "okhp3-application-answer-bank"):
            self.assertIn(name, text)
        patterns = SKILLS / "okhp3-job-application-completion/references/portal-patterns.md"
        self.assertIn("okhp3-shared-application-files", patterns.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
