"""Résumé stamp: visible prepared date, private organizing metadata, no personal payload."""
import filecmp
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "capabilities", "resume-representative", "skills")
CANON = os.path.join(SKILLS, "okhp3-targeted-resume")
COPIES = ("okhp3-resume-quality-gate", "okhp3-resume-corpus-perfection")
SCRIPT = os.path.join(CANON, "scripts", "resume_stamp.py")
BUILDER = os.path.join(CANON, "scripts", "build_resume_template.py")

try:
    import docx  # noqa: F401
    HAVE_DOCX = True
except ImportError:
    HAVE_DOCX = False


def build_template(folder):
    out = os.path.join(folder, "resume-template.docx")
    subprocess.run([sys.executable, BUILDER, "--out", out], check=True, capture_output=True)
    return out


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


class StampCopiesTest(unittest.TestCase):
    @unittest.skipUnless(HAVE_DOCX, "python-docx unavailable")
    def test_builder_requires_an_explicit_fresh_destination(self):
        with tempfile.TemporaryDirectory() as folder:
            cmd = [sys.executable, BUILDER]
            result = subprocess.run(cmd, cwd=folder, capture_output=True)
            self.assertEqual(2, result.returncode)
            self.assertEqual([], os.listdir(folder))
            child = os.path.join(folder, "supporting-details")
            os.mkdir(child)
            target = build_template(child)
            with open(target, "wb") as draft:
                draft.write(b"reviewed")
            result = subprocess.run(cmd + ["--out", target], cwd=folder, capture_output=True)
            self.assertNotEqual(0, result.returncode)
            with open(target, "rb") as draft:
                self.assertEqual(b"reviewed", draft.read())

    def test_copies_match_the_canonical_skill(self):
        for skill in COPIES:
            for rel in ("scripts/resume_stamp.py", "references/stamp.md"):
                with self.subTest(skill=skill, file=rel):
                    self.assertTrue(filecmp.cmp(os.path.join(CANON, rel), os.path.join(SKILLS, skill, rel),
                                                shallow=False))

    def test_no_binary_assets_ship_with_the_stamp_skills(self):
        for skill in ("okhp3-targeted-resume",) + COPIES:
            for root, _, files in os.walk(os.path.join(SKILLS, skill)):
                for name in files:
                    with self.subTest(skill=skill, file=name):
                        self.assertNotRegex(name, r"\.(docx|dotx|pdf|zip)$")

    @unittest.skipUnless(HAVE_DOCX, "python-docx is not installed")
    def test_template_carries_placeholders_and_no_identity(self):
        with zipfile.ZipFile(build_template(tempfile.mkdtemp())) as z:
            core = z.read("docProps/core.xml").decode("utf8")
            body = z.read("word/document.xml").decode("utf8")
            self.assertNotIn("docProps/custom.xml", z.namelist())
        for tag in ("dc:creator", "cp:lastModifiedBy", "dc:title", "cp:keywords"):
            self.assertIsNone(re.search(rf"<{tag}>[^<]+</{tag}>", core), tag)
        self.assertIn("[Full Name]", body)
        self.assertNotRegex(body, r"@[A-Za-z0-9-]+\.[a-z]{2,}|\(\d{3}\)|\d{3}-\d{3}-\d{4}")


@unittest.skipUnless(HAVE_DOCX, "python-docx is not installed")
class StampBehaviorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.draft = os.path.join(self.tmp, "draft.docx")
        os.replace(build_template(self.tmp), self.draft)
        self.jd = os.path.join(self.tmp, "posting.md")
        with open(self.jd, "w") as f:
            f.write("Synthetic posting text")

    def record(self, **extra):
        rec = {"candidate": "Pat Example", "company": "Example Corp", "job_title": "Solutions Architect",
               "requisition_id": "R-1", "job_description": self.jd, "application_date": "2026-12-02",
               "status": "submitted", **extra}
        path = os.path.join(self.tmp, "record.json")
        with open(path, "w") as f:
            json.dump(rec, f)
        return path

    def test_stamp_writes_footer_and_organizing_properties_only(self):
        out = run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        self.assertEqual(out.returncode, 0, out.stderr)
        info = json.loads(out.stdout)
        self.assertEqual(info["footer"], ["Prepared Dec 2, 2026  \u00b7  Page 1 of 1"])
        custom = info["custom"]
        self.assertEqual(custom["Resume.Version"], "1")
        self.assertEqual(custom["Resume.JobDescriptionFile"], "posting.md")
        self.assertEqual(len(custom["Resume.JobDescriptionSha256"]), 64)
        self.assertNotIn(self.tmp, json.dumps(info))
        self.assertEqual(info["core"]["keywords"], "Example Corp; Solutions Architect; R-1; v1; submitted")
        self.assertEqual(run("check", "--file", self.draft).returncode, 0)

    def test_revision_names_parent_and_inherits_posting(self):
        run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        copy = os.path.join(self.tmp, "draft-PFCT.docx")
        rec = os.path.join(self.tmp, "hindsight.json")
        with open(rec, "w") as f:
            json.dump({"status": "hindsight", "change_note": "Hindsight copy"}, f)
        out = run("stamp", "--file", self.draft, "--out", copy, "--parent", self.draft, "--record", rec,
                  "--prepared", "2026-12-09")
        self.assertEqual(out.returncode, 0, out.stderr)
        custom = json.loads(out.stdout)["custom"]
        self.assertEqual(custom["Resume.Version"], "2")
        self.assertEqual(custom["Resume.ParentFile"], "draft.docx")
        self.assertEqual(custom["Resume.ApplicationDate"], "2026-12-02")
        self.assertEqual(custom["Resume.Company"], "Example Corp")
        self.assertEqual([h["v"] for h in json.loads(custom["Resume.History"])], [1, 2])

    def test_refuses_paths_and_keyword_lists(self):
        bad = self.record(company="C:\\Users\\someone\\Employers")
        self.assertNotEqual(run("stamp", "--file", self.draft, "--record", bad).returncode, 0)
        many = self.record(tags=["a", "b", "c", "d"])
        self.assertNotEqual(run("stamp", "--file", self.draft, "--record", many).returncode, 0)

    def test_check_fails_an_unstamped_or_stuffed_file(self):
        self.assertNotEqual(run("check", "--file", self.draft).returncode, 0)
        run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        import docx as D
        doc = D.Document(self.draft)
        doc.core_properties.keywords = "; ".join(f"k{i}" for i in range(20))
        doc.save(self.draft)
        result = run("check", "--file", self.draft)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("organizing tags", result.stdout)

    def test_first_page_mode_leaves_no_stamp_on_later_pages(self):
        out = run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02",
                  "--footer", "first")
        self.assertEqual(json.loads(out.stdout)["footer"], ["Prepared Dec 2, 2026  \u00b7  Page 1 of 1"])
        self.assertEqual(run("check", "--file", self.draft).returncode, 0)
        again = run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-03",
                    "--footer", "first")
        self.assertEqual(json.loads(again.stdout)["footer"], ["Prepared Dec 3, 2026  \u00b7  Page 1 of 1"])

    def test_comments_added_after_stamping_fail_the_check(self):
        run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        import docx as D
        doc = D.Document(self.draft)
        doc.core_properties.comments = "reviewer note"
        doc.save(self.draft)
        result = run("check", "--file", self.draft)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("comments", result.stdout)

    def test_other_custom_properties_keep_their_types_and_do_not_start_a_revision(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("resume_stamp", SCRIPT)
        R = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(R)
        typed = ('<property fmtid="{D5CDD505-2E9C-101B-9397-08002B2CF9AE}" pid="5" name="Reviewed">'
                 '<vt:bool>true</vt:bool></property>')
        R.write_custom(self.draft, {})
        with zipfile.ZipFile(self.draft) as z:
            parts = {i.filename: z.read(i.filename) for i in z.infolist()}
        parts["docProps/custom.xml"] = parts["docProps/custom.xml"].replace(b"</Properties>", typed.encode() + b"</Properties>")
        with zipfile.ZipFile(self.draft, "w") as z:
            for name, data in parts.items():
                z.writestr(name, data)
        out = run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout)["custom"]["Resume.Version"], "1")
        with zipfile.ZipFile(self.draft) as z:
            xml = z.read("docProps/custom.xml").decode("utf8")
        self.assertIn("<vt:bool>true</vt:bool>", xml)
        pids = re.findall(r'pid="(\d+)"', xml)
        self.assertEqual(len(pids), len(set(pids)))

    def test_missing_job_description_file_is_refused(self):
        rec = self.record(job_description=os.path.join(self.tmp, "gone.md"))
        result = run("stamp", "--file", self.draft, "--record", rec)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not found", result.stderr)

    def test_a_different_opening_does_not_inherit_posting_details(self):
        run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        new = os.path.join(self.tmp, "newco.json")
        with open(new, "w") as f:
            json.dump({"company": "NewCo", "job_title": "Platform Architect"}, f)
        reuse = os.path.join(self.tmp, "newco.docx")
        out = run("stamp", "--file", self.draft, "--out", reuse, "--parent", self.draft, "--record", new)
        custom = json.loads(out.stdout)["custom"]
        self.assertEqual(custom["Resume.Company"], "NewCo")
        for key in ("RequisitionId", "ApplicationDate", "JobDescriptionFile", "JobDescriptionSha256"):
            self.assertNotIn("Resume." + key, custom)
        self.assertEqual(custom["Resume.ParentFile"], "draft.docx")

    def test_an_explicit_empty_value_clears_an_inherited_field(self):
        run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        clear = os.path.join(self.tmp, "clear.json")
        with open(clear, "w") as f:
            json.dump({"requisition_id": "", "status": "draft"}, f)
        out = run("stamp", "--file", self.draft, "--record", clear)
        custom = json.loads(out.stdout)["custom"]
        self.assertNotIn("Resume.RequisitionId", custom)
        self.assertEqual(custom["Resume.Company"], "Example Corp")

    def test_even_page_footer_is_stamped_and_checked(self):
        import docx as D
        doc = D.Document(self.draft)
        doc.settings.odd_and_even_pages_header_footer = True
        doc.sections[0].even_page_footer.add_paragraph("Prepared Jan 1, 2020")
        doc.save(self.draft)
        out = run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        footers = json.loads(out.stdout)["footer"]
        self.assertEqual(len(footers), 2)
        self.assertTrue(all("Dec 2, 2026" in f for f in footers))
        self.assertEqual(run("check", "--file", self.draft).returncode, 0)
        doc = D.Document(self.draft)
        for p in list(doc.sections[0].even_page_footer.paragraphs):
            p._p.getparent().remove(p._p)
        doc.save(self.draft)
        result = run("check", "--file", self.draft)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("even-page", result.stdout)

    def test_check_fails_a_comma_separated_keyword_list(self):
        run("stamp", "--file", self.draft, "--record", self.record(), "--prepared", "2026-12-02")
        import docx as D
        doc = D.Document(self.draft)
        doc.core_properties.keywords = ", ".join(f"k{i}" for i in range(40))
        doc.save(self.draft)
        result = run("check", "--file", self.draft)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("organizing tags", result.stdout)


if __name__ == "__main__":
    unittest.main()
