"""Run the portable regressions and an offline cross-package handoff."""
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "capabilities/resume-representative/skills"
PACKAGES = {
    "capacity": "capacity",
    "submission-proof": "attachment_check",
    "status-reconcile": "tracker_exception",
}


def package(name):
    return ROOT / ("okhp3-application-" + name)


def load_tests(loader, tests, pattern):
    for name, module in PACKAGES.items():
        cases = package(name) / "evals"
        suite = unittest.TestLoader().discover(str(cases), pattern=f"test_{module}.py")
        if not suite.countTestCases():
            raise RuntimeError(f"No regression tests discovered in {cases}")
        tests.addTests(suite)
    return tests


class HandoffTests(unittest.TestCase):
    def test_reverted_draft_then_partial_reconciliation(self):
        tools = {name: runpy.run_path(str(package(name) / "scripts" / f"{module}.py"))
                 for name, module in PACKAGES.items()}
        decide = tools["capacity"]["decide"]
        observe = tools["submission-proof"]["Observation"]
        assess = tools["submission-proof"]["assess"]
        reconcile = tools["status-reconcile"]["plan"]
        approved = {"q": "v2", "r": "v3"}
        events = [observe("p", role, "review", "v1") for role in approved]
        binding = dict(pool="p", target="q", revision="rev", worker="w")
        state = dict(**binding, priority=["q", "r"], pending=[], identity_verified=True,
                     attempt="clear", posting="open", claim=dict(**binding, exclusive=True),
                     capacity=dict(pool="p", revision="rev", count=0, limit=1,
                                   complete=True, active=[]))
        for expected in ("hold", "handoff"):
            checked = assess("p", approved, events)["drafts"]["q"]
            state["review"] = dict(**binding, eligible=True, agreements=True, authorized=True,
                                   file_verified=checked == "verified_selection_and_fields",
                                   answers_verified=checked == "verified_selection_and_fields")
            self.assertEqual(decide(state)["decision"], expected)
            if expected == "hold":
                events.append(observe("p", "q", "final", "v2", True, True, True, True))
        state.update(attempt="uncertain")
        self.assertEqual(decide(state)["reason"], "verify_attempt")
        state.update(attempt="confirmed")
        self.assertEqual(decide(state)["decision"], "reconcile")
        key = ["p", "t", "q", "direct", "a", "form"]
        proof = dict(key=key, kind="exact_receipt", milestone="event")
        rows = {"board": dict(key=key, milestone="event", owner="w", authorized=True,
                              guarded=True, kind="tracker", state="pending",
                              expected_stage="Applied", stage="Applied"),
                "archive": dict(key=key, milestone="event", state="verified")}
        result = reconcile(key=key, actor="w", override_authorized=True, evidence=proof,
                           destinations=rows)
        self.assertEqual(result["actions"], {"board": "plan_note_only", "archive": "unchanged"})
        rows["board"]["state"] = "verified"
        result = reconcile(key=key, actor="w", override_authorized=True, evidence=proof,
                           destinations=rows)
        state["reconciled"] = result["state"] == "resolved"
        self.assertEqual(decide(state)["decision"], "stop")
