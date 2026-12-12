"""Structural gates for job-board adapter packages; these tests do not execute an agent skill."""
import json
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "capabilities/resume-representative/skills"
# Board packages opt in by name so a package with its own eval schema is not
# held to this one by accident.
NAMES = ("okhp3-snagajob-job-board", "okhp3-ziprecruiter-job-board")
PACKAGES = [SKILLS / n for n in NAMES if (SKILLS / n / "SKILL.md").is_file()]
PRIVATE_PATTERNS = (
    re.compile(r"notion\.so|collection://", re.I),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    re.compile(r"\b\d{3}[-. ]\d{3}[-. ]\d{4}\b"),
)


class JobBoardPackageTests(unittest.TestCase):
    def test_at_least_one_package(self):
        self.assertEqual(len(NAMES), len(PACKAGES), "Missing job-board packages must fail.")

    def test_metadata_and_limits(self):
        for package in PACKAGES:
            with self.subTest(package=package.name):
                text = (package / "SKILL.md").read_text(encoding="utf-8")
                parts = text.split("---", 2)
                self.assertEqual("", parts[0])
                meta = yaml.safe_load(parts[1])
                self.assertEqual(package.name, meta["name"])
                self.assertRegex(meta["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(meta["name"]), 36)
                self.assertTrue(0 < len(meta["description"]) <= 1024)
                self.assertEqual("MIT", meta["license"])
                for field in ("author", "version", "category", "origin", "homepage", "author-github", "in_scope", "out_of_scope"):
                    self.assertIsInstance(meta["metadata"][field], str)
                    self.assertTrue(meta["metadata"][field])
                self.assertLess(len(parts[2].splitlines()), 500)
                self.assertTrue((package / "LICENSE.md").is_file())

    def test_links_json_and_style(self):
        for package in PACKAGES:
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

    def test_no_private_data(self):
        for package in PACKAGES:
            for source in package.rglob("*"):
                if source.is_file() and source.suffix in {".md", ".json"}:
                    text = source.read_text(encoding="utf-8")
                    for pattern in PRIVATE_PATTERNS:
                        self.assertIsNone(pattern.search(text), f"{source}: {pattern.pattern}")

    def test_development_cases_and_truthful_status(self):
        for package in PACKAGES:
            data = json.loads((package / "evals/evals.json").read_text(encoding="utf-8"))
            self.assertEqual(package.name, data["skill_name"])
            self.assertEqual("not-run", data["evaluation_status"])
            self.assertEqual("external-required", data["holdout"]["status"])
            self.assertIs(data["holdout"]["holdout_seen"], True)
            self.assertEqual([], data["holdout"]["cases"])
            self.assertEqual(0, data["acceptance"]["critical_failures_allowed"])
            ids = [case["id"] for case in data["evals"]]
            self.assertGreaterEqual(len(ids), 6)
            self.assertEqual(len(ids), len(set(ids)))
            for case in data["evals"]:
                self.assertEqual("development", case["partition"])
                self.assertTrue(case["prompt"] and case["fixture"])
                self.assertGreaterEqual(len(case["expectations"]), 3)
                self.assertTrue(all(e["critical"] and e["text"] for e in case["expectations"]))

if __name__ == "__main__":
    unittest.main()
