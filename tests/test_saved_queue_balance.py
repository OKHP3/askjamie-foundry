"""Exercise the portable queue checker during the repository test run."""

from pathlib import Path
import unittest


def load_tests(loader, tests, pattern):
    skills = Path(__file__).resolve().parents[1] / "capabilities/resume-representative/skills"
    cases = skills / "okhp3-saved-opportunity-triage/evals"
    suite = unittest.TestLoader().discover(str(cases), pattern="test_balance_queue.py")
    if not suite.countTestCases():
        raise RuntimeError("No queue tests discovered")
    return suite
