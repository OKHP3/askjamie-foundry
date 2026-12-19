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

    def test_duration_and_scale_words_do_not_count_named_things(self):
        cases = {
            "Five years managing teams": set(),
            "2 years leading projects": set(),
            "Three full years managing teams": set(),
            "Reviewed two-year projects": set(),
            "Replaced four-year-old systems": set(),
            "Supported six hundred users": set(),
            "Supported 600 users": {"600"},
            "Ten thousand active users": set(),
            "Two million users": set(),
            "Led two million-dollar projects": {"2"},
            "Led three hundred-person teams": {"3"},
            "Led four million-dollar regional projects": {"4"},
            "Six hundred and five users": set(),
            "Twenty six users": set(),
            "Trained three technical support teams": {"3"},
            "Two year-long workshops": {"2"},
            "Five years managing three regional teams": {"3"},
            "Six months leading two cross-functional regional projects": {"2"},
            "Supported four year-end releases": {"4"},
        }
        for grader in GRADERS:
            numbers_in = runpy.run_path(str(SKILLS / grader / "scripts/grade_resumes.py"))["numbers_in"]
            for text, expected in cases.items():
                with self.subTest(grader=grader, text=text):
                    self.assertEqual(expected, numbers_in(text))

    def test_masters_and_drafts_use_the_same_count_boundaries(self):
        ledger = {"hard_gates": [], "soft_checks": [], "canonical_metrics": [],
                  "honest_scoping_markers": [], "contact": {}}
        for grader in GRADERS:
            with self.subTest(grader=grader):
                api = runpy.run_path(str(SKILLS / grader / "scripts/grade_resumes.py"))
                master = api["numbers_in"]("Five years in IT. Supported 600 users.")
                draft = api["grade"]("Five years managing teams. Supported six hundred users.",
                                     1, ledger, master)
                self.assertEqual([], draft["unverified_numbers"])
                self.assertEqual(25, draft["fact"])

                master = api["numbers_in"]("Five years managing teams. Supported six hundred users.")
                draft = api["grade"]("Led five teams and supported six users.", 1, ledger, master)
                self.assertEqual(["5", "6"], draft["unverified_numbers"])
                self.assertEqual(23, draft["fact"])

    def test_scorer_version_matches_rubric(self):
        rubric = (SKILLS / GRADERS[0] / "references/rubric.md").read_text(encoding="utf-8")
        for grader in GRADERS:
            with self.subTest(grader=grader):
                api = runpy.run_path(str(SKILLS / grader / "scripts/grade_resumes.py"))
                self.assertEqual("2026-12-19.1", api["RUBRIC_VERSION"])
                self.assertIn(f"(scorer {api['RUBRIC_VERSION']})", rubric)


if __name__ == "__main__":
    unittest.main()
