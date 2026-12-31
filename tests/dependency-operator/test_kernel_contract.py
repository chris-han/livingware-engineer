"""Portable pure-kernel contract. Run directly or from unittest discovery.

An independent product supplies DEPENDENCY_KERNEL_DIR pointing at its exact
pinned copy. This file and its synthetic fixture have no host/runtime imports.
"""
import copy
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, os.environ.get("DEPENDENCY_KERNEL_DIR",
                                 str(ROOT / "skills/writing-plans/scripts")))
import dependency_kernel as kernel


def package(name, seconds=1, **kw):
    return dict(source=f"fixture/{name}", check="verify fixture", authorized=True,
                revision="p1", duration=dict(seconds=seconds, kind="estimated",
                                             ref="fixture estimate", revision="p1"),
                produces=[name], **kw)


def plan():
    return dict(revision="r1", goal=[["final"], ["target-proof"]], facts={},
                packages={
                    "cpu": package("cpu", 3),
                    "gpu": package("gpu", 8, resources=["GPU"]),
                    "proof": package("proof", 4),
                    "final": package("final", 2, requires=[["cpu"], ["gpu"]],
                                     acceptance=[["proof"]]),
                })


def satisfy(p, prop, ref="verified"):
    p["facts"][prop] = [dict(property=prop, status="SATISFIED", ref=ref)]


class KernelContract(unittest.TestCase):
    def test_projection_shapes_and_independent_proof(self):
        p = plan()
        before = copy.deepcopy(p)
        expected = kernel.calculate(p)
        for operation in ("derive", "validate", "ready", "resume", "explain"):
            self.assertEqual(kernel.project_operation(p, operation), expected)
        self.assertEqual(expected["ready"], ["cpu", "gpu", "proof"])
        self.assertEqual(expected["unresolved"], ["target-proof"])
        self.assertEqual(kernel.project_operation(p, "next"),
                         dict(revision="r1", ready=["cpu", "gpu", "proof"], next="cpu"))
        result = kernel.project_operation(p, "explain", package="final")
        self.assertEqual(result["reasons"]["requires"], [{"cpu": "UNKNOWN"}, {"gpu": "UNKNOWN"}])
        self.assertEqual(result["reasons"]["acceptance_requires"], [{"proof": "UNKNOWN"}])
        self.assertFalse(result["ready"])
        self.assertEqual(kernel.project_operation(p, "snapshot"), before)
        self.assertEqual(p, before)

    def test_timing_alternative_cycle_unknown_and_resource(self):
        p = plan()
        self.assertEqual(kernel.project_operation(p, "critical-path")["status"], "CONDITIONAL")
        satisfy(p, "target-proof")
        p["occupied"] = ["GPU"]
        actual = kernel.project_operation(p, "critical-path")
        self.assertEqual(actual["dependency_lower_bound_seconds"], 10)
        self.assertEqual(actual["critical_path"], ["gpu", "final"])
        self.assertEqual(actual["ready"], ["cpu", "proof"])
        self.assertEqual(actual["occupied_conflicts"], {"GPU": ["gpu"]})
        self.assertFalse(actual["resource_constrained_schedule"])
        p["packages"]["final"]["requires"] = [["cpu", "gpu"]]
        self.assertEqual(kernel.project_operation(p, "critical-path")["status"], "CONDITIONAL")
        satisfy(p, "cpu")
        self.assertEqual(kernel.project_operation(p, "critical-path")["dependency_lower_bound_seconds"], 4)
        p = plan()
        satisfy(p, "target-proof")
        p["packages"]["gpu"]["requires"] = [["final"]]
        self.assertEqual(kernel.project_operation(p, "critical-path")["status"], "UNKNOWN")
        p = plan()
        satisfy(p, "target-proof")
        p["packages"]["gpu"]["duration"]["revision"] = "stale"
        self.assertIsNone(kernel.project_operation(p, "critical-path")["dependency_lower_bound_seconds"])

    def test_scope_facts_authority_and_impact(self):
        p = plan()
        p["packages"]["cpu"]["authorized"] = False
        self.assertNotIn("cpu", kernel.project_operation(p, "ready")["ready"])
        p["packages"]["cpu"]["authorized"] = True
        p["facts"]["cpu"] = [dict(property="wrong-property", status="SATISFIED", ref="foreign")]
        self.assertEqual(kernel.project_operation(p, "ready")["evidence_state"]["cpu"], "UNKNOWN")
        satisfy(p, "cpu")
        p["packages"]["cpu"]["state"] = "done"
        p["occupied"] = ["GPU"]
        q = copy.deepcopy(p); q["revision"] = "r2"; q["occupied"] = []
        self.assertEqual(kernel.project_operation(q, "impact", before=p),
                         kernel.impact(p, q))
        self.assertEqual(kernel.project_operation(q, "impact", before=p)["newly_ready"], ["gpu"])
        self.assertEqual(kernel.project_operation(q, "impact", before=p)["preserved_acceptance"], ["cpu"])
        self.assertEqual(kernel.project_operation(p, "impact", before=p)["potentially_affected"], [])
        q["facts"]["cpu"][0]["status"] = "STALE"
        self.assertIn("cpu", kernel.project_operation(q, "impact", before=p)["potentially_affected"])

    def test_resume_custody_is_explicit_and_negative_controls(self):
        p = plan(); p["packages"]["gpu"]["state"] = "running"
        self.assertNotIn("reconcile_before_retry", kernel.project_operation(p, "resume"))
        self.assertEqual(kernel.project_operation(p, "resume", reconcile_running=True)["reconcile_before_retry"], ["gpu"])
        for operation, opts, message in (
            ("impact", {}, "impact needs --before"),
            ("explain", {"package": "not-present"}, "unknown package: not-present"),
            ("transition", {}, "unsupported dependency projection"),
        ):
            with self.assertRaisesRegex(ValueError, message):
                kernel.project_operation(p, operation, **opts)
        p["goal"] = [[]]
        with self.assertRaisesRegex(ValueError, "empty OR-group"):
            kernel.project_operation(p, "ready")


if __name__ == "__main__":
    unittest.main()
