"""Small counts of named things are policed by both résumé graders."""
import runpy
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "capabilities/resume-representative/skills"
GRADERS = ("okhp3-resume-quality-gate", "okhp3-resume-corpus-perfection")


class SmallCountTests(unittest.TestCase):
    def test_graders_match(self):
        texts = [(SKILLS / g / "scripts/grade_resumes.py").read_text(encoding="utf-8") for g in GRADERS]
        self.assertEqual(texts[0], texts[1])

    def test_counts_of_named_things(self):
        for grader in GRADERS:
            with self.subTest(grader=grader):
                api = runpy.run_path(str(SKILLS / grader / "scripts/grade_resumes.py"))
                numbers_in = api["numbers_in"]
                self.assertEqual({"6"}, numbers_in("Benchmarked six local models; two passed."))
                self.assertEqual({"8"}, numbers_in("Drafted an eight-part LinkedIn series."))
                self.assertEqual({"3", "20"}, numbers_in("Built 3 agents for 20 designers."))
                self.assertEqual(set(), numbers_in("Selected six for migration in one team review."))
                self.assertEqual(set(), numbers_in("Two pages, 5 years in IT."))
                self.assertEqual({"42"}, numbers_in("Cut spend 42%."))


if __name__ == "__main__":
    unittest.main()
