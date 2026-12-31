"""Deterministic advisory projection tests, not scheduling or agent-behavior evidence."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "skills/writing-plans/scripts"))
import dependency_operator as operator


def package(name, seconds, **kw):
    p = dict(source=f"contract/{name}", check="verify fixture", authorized=True,
             produces=[name], revision="p1", **kw)
    if seconds is not None:
        p["duration"] = dict(seconds=seconds, kind="estimated", ref="fixture estimate",
                             revision="p1")
    return p


def snapshot():
    return dict(revision="r1", goal=[["final"]], facts={}, packages={
        "cpu": package("cpu", 3),
        "gpu": package("gpu", 8, resources=["GPU"]),
        "final": package("final", 2, requires=[["cpu"], ["gpu"]]),
    })


def satisfy(plan, prop):
    plan["facts"][prop] = [dict(property=prop, ref="qualified fixture", status="SATISFIED")]


class CriticalPath(unittest.TestCase):
    def test_parallel_chain_and_ready_unchanged(self):
        p = snapshot()
        before = copy.deepcopy(p)
        actual = operator.critical_path(p)
        self.assertEqual(actual["status"], "PROJECTED")
        self.assertEqual(actual["dependency_lower_bound_seconds"], 10)
        self.assertEqual(actual["critical_path"], ["gpu", "final"])
        self.assertEqual(actual["ready"], operator.calculate(p)["ready"])
        self.assertEqual(actual["duration_basis"]["gpu"]["revision"], "p1")
        self.assertEqual(p, before)

    def test_occupancy_and_exclusive_conflicts_are_not_precedence(self):
        p = snapshot()
        p["packages"]["cpu"]["resources"] = ["CPU"]
        p["packages"]["other"] = package("other", 6, resources=["GPU"])
        p["packages"]["final"]["requires"].append(["other"])
        p["occupied"] = ["GPU"]
        actual = operator.critical_path(p)
        self.assertEqual(actual["ready"], ["cpu"])
        self.assertEqual(actual["dependency_lower_bound_seconds"], 10)
        self.assertEqual(actual["resource_conflicts"]["GPU"], ["gpu", "other"])
        self.assertEqual(actual["occupied_conflicts"]["GPU"], ["gpu", "other"])
        self.assertFalse(actual["resource_constrained_schedule"])

    def test_unselected_or_and_multiple_producers_are_conditional(self):
        p = snapshot()
        p["packages"]["alt"] = package("alt", 1)
        p["packages"]["final"]["requires"][1] = ["gpu", "alt"]
        actual = operator.critical_path(p)
        self.assertEqual(actual["status"], "CONDITIONAL")
        self.assertIsNone(actual["dependency_lower_bound_seconds"])
        self.assertEqual(actual["unresolved_routes"][0]["candidates"], ["alt", "gpu"])
        satisfy(p, "alt")
        self.assertEqual(operator.critical_path(p)["dependency_lower_bound_seconds"], 5)
        p = snapshot()
        p["packages"]["alternative"] = package("alternative", 1)
        p["packages"]["alternative"]["produces"] = ["gpu"]
        self.assertIsNone(operator.critical_path(p)["dependency_lower_bound_seconds"])

    def test_unknown_duration_revision_and_external_input(self):
        for duration in (None, {"seconds": 0, "kind": "estimated", "ref": "x", "revision": "old"},
                         {"seconds": True, "kind": "estimated", "ref": "x", "revision": "p1"},
                         {"seconds": 1, "kind": "estimated", "ref": "", "revision": "p1"}):
            with self.subTest(duration=duration):
                p = snapshot()
                p["packages"]["gpu"]["duration"] = duration
                result = operator.critical_path(p)
                self.assertEqual(result["status"], "UNKNOWN")
                self.assertIsNone(result["dependency_lower_bound_seconds"])
                self.assertIn("gpu", result["unknown_durations"])
        p = snapshot()
        p["packages"]["gpu"]["requires"] = [["external"]]
        result = operator.critical_path(p)
        self.assertEqual(result["status"], "CONDITIONAL")
        self.assertIsNone(result["dependency_lower_bound_seconds"])
        self.assertEqual(result["unresolved_routes"][0]["properties"], ["external"])

    def test_completed_qualified_evidence_and_changed_acceptance(self):
        p = snapshot()
        p["packages"]["gpu"]["state"] = "done"
        self.assertEqual(operator.critical_path(p)["status"], "UNKNOWN")
        satisfy(p, "gpu")
        self.assertEqual(operator.critical_path(p)["dependency_lower_bound_seconds"], 5)
        p["packages"]["proof"] = package("proof", 7)
        p["packages"]["final"]["acceptance"] = [["proof"]]
        actual = operator.critical_path(p)
        self.assertEqual(actual["dependency_lower_bound_seconds"], 7)
        self.assertEqual(actual["critical_path"], ["proof"])
        self.assertIn("proof", actual["open_acceptance"][0]["properties"])
        satisfy(p, "proof")
        self.assertEqual(operator.critical_path(p)["dependency_lower_bound_seconds"], 5)
        satisfy(p, "cpu")
        satisfy(p, "final")
        actual = operator.critical_path(p)
        self.assertEqual(actual["status"], "SATISFIED")
        self.assertEqual(actual["dependency_lower_bound_seconds"], 0)

    def test_cycle_unauthorized_and_running_duration(self):
        p = snapshot()
        p["packages"]["gpu"]["requires"] = [["final"]]
        actual = operator.critical_path(p)
        self.assertEqual(actual["status"], "UNKNOWN")
        self.assertTrue(actual["cycle_or_downstream"])
        self.assertIsNone(actual["dependency_lower_bound_seconds"])
        p = snapshot()
        p["packages"]["gpu"]["authorized"] = False
        self.assertEqual(operator.critical_path(p)["status"], "CONDITIONAL")
        p = snapshot()
        p["packages"]["gpu"]["state"] = "running"
        self.assertEqual(operator.critical_path(p)["status"], "UNKNOWN")
        p["packages"]["gpu"]["duration"]["remaining"] = True
        result = operator.critical_path(p)
        self.assertEqual(result["dependency_lower_bound_seconds"], 10)
        self.assertEqual(result["occupied_lanes"], ["GPU"])
        self.assertEqual(result["occupied_conflicts"], {})

    def test_cli_graph_and_simple_plan(self):
        script = ROOT / "skills/writing-plans/scripts/dependency_operator.py"
        with tempfile.TemporaryDirectory() as temp:
            plan = Path(temp) / "p.md"
            plan.write_text("# simple\nDo an ordinary fix.\n")
            def run(op):
                return json.loads(subprocess.check_output([sys.executable, str(script), op, str(plan)]))
            self.assertEqual(run("critical-path")["status"], "NOT_APPLICABLE")
            plan.write_text("```livingware-dependencies\n" + json.dumps(snapshot()) + "\n```\n")
            self.assertEqual(run("critical-path")["dependency_lower_bound_seconds"], 10)
            self.assertNotIn("critical_path", run("ready"))
            seed = Path(temp) / "seed.json"
            seed.write_text(json.dumps(snapshot()))
            plan.write_text("<!-- livingware-dependencies: sqlite -->\n")
            subprocess.check_output([sys.executable, str(script), "init", str(plan), "--from", str(seed)])
            db = plan.with_suffix(".deps.sqlite3")
            before = db.read_bytes()
            self.assertEqual(run("critical-path")["dependency_lower_bound_seconds"], 10)
            self.assertEqual(db.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
