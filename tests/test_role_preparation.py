"""Filing regressions for private role packets. All data is synthetic."""
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1] / "capabilities/resume-representative/skills"


class RolePreparationTests(unittest.TestCase):
    def test_opening_workflows_carry_the_route_when_installed_alone(self):
        for name in (
            "career-file-routing", "posting-verification", "job-description-decoder",
            "job-application-completion", "job-screening-handoff", "targeted-resume",
            "resume-generator", "resume-quality-gate", "role-success-discovery",
            "role-to-practice", "offer-decision", "interview-intelligence",
            "interview-evidence-map", "interview-cue-cards", "interview-questions",
            "interview-follow-up-draft",
        ):
            with self.subTest(skill=name):
                text = (SKILLS / ("okhp3-" + name) / "SKILL.md").read_text("utf-8")
                body = text.split("---", 2)[2]
                self.assertIn("`supporting-details`", body)
                self.assertNotIn("beside the résumé", body)

    def test_private_drafts_do_not_enter_the_resume_catalog(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            role = root / "Example Works Analyst R-42"
            prep = role / "supporting-details"
            prep.mkdir(parents=True)
            final = role / "resume.docx"
            final.touch()
            (prep / "resume-draft.docx").touch()
            jd = prep / "job-description-2026-01-02.md"
            jd.write_text("Requirements for R-42. " * 30, encoding="utf-8")
            for grader in ("resume-quality-gate", "resume-corpus-perfection"):
                with self.subTest(grader=grader):
                    script = SKILLS / ("okhp3-" + grader) / "scripts/grade_resumes.py"
                    api = runpy.run_path(str(script))
                    self.assertEqual([str(final)], api["discover"](str(root)))
                    self.assertEqual(str(jd), api["find_jd"](str(role))[0])

    def test_decoder_output_boundary(self):
        script = SKILLS / "okhp3-job-description-decoder/scripts/test_decode_posting.py"
        result = subprocess.run([sys.executable, "-B", str(script)], capture_output=True)
        self.assertEqual(0, result.returncode, result.stderr)


if __name__ == "__main__":
    unittest.main()
