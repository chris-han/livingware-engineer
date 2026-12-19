import copy
import importlib.util
import json
from pathlib import Path
import unittest
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "skills/writing-plans/scripts"))
SPEC = importlib.util.spec_from_file_location(
    "operator", ROOT / "skills/writing-plans/scripts/dependency_operator.py")
operator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(operator)


class Dependencies(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(Path(__file__).with_name("dependency-fixture.json").read_text())

    def fact(self, prop, status="SATISFIED", actual=None, ref="observed-r1"):
        self.plan["facts"].setdefault(prop, []).append(
            dict(property=actual or prop, ref=ref, status=status))

    def test_derive_and_independent_ready(self):
        result = operator.calculate(self.plan)
        self.assertEqual(result["ready"], ["ui"])
        self.assertEqual(result["work"], ["journey", "packA", "ui"])
        self.assertEqual(result["unresolved"], ["case/doc@1", "case/library@1", "case/pack-b@1"])

    def test_partial_alt_support_and_resume(self):
        self.fact("case/ui@1")
        self.plan["packages"]["ui"]["state"] = "done"
        self.fact("case/doc@1")
        self.fact("case/pack-a@1", actual="other/pack-a@1")
        self.fact("case/pack-b@1")
        self.assertEqual(operator.calculate(self.plan)["ready"], ["journey"])
        self.assertEqual(operator.calculate(self.plan)["accepted"], ["ui"])

    def test_stale_conflict_are_never_positive(self):
        self.fact("case/doc@1", "STALE")
        self.fact("case/pack-b@1")
        self.fact("case/pack-b@1", "UNSATISFIED")
        got = operator.calculate(self.plan)
        self.assertEqual(got["ready"], ["ui"])
        self.assertEqual(got["evidence_state"]["case/pack-b@1"], "CONFLICT")

    def test_impact_preserves_independent_work(self):
        self.fact("case/ui@1")
        self.plan["packages"]["ui"]["state"] = "done"
        before = copy.deepcopy(self.plan)
        self.plan["revision"] = "r2"
        self.fact("case/doc@1")
        self.fact("case/pack-b@1")
        now = operator.impact(before, self.plan)
        self.assertEqual(now["potentially_affected"], ["journey", "packA"])
        self.assertEqual(now["newly_ready"], ["journey"])
        self.assertEqual(now["preserved_acceptance"], ["ui"])

    def test_revoked_consumption_and_alt(self):
        self.fact("case/doc@1")
        self.fact("case/pack-a@1", ref="old-ref")
        self.fact("case/pack-b@1", ref="other-ref")
        self.plan["packages"]["journey"]["consumed"] = ["old-ref"]
        before = copy.deepcopy(self.plan)
        self.plan["revision"] = "r2"
        self.plan["facts"]["case/pack-a@1"][0]["status"] = "STALE"
        self.assertIn("journey", operator.calculate(self.plan)["ready"])
        self.assertEqual(operator.impact(before, self.plan)["recheck_consumption"], ["journey"])

    def test_closed_cycle_not_mistaken_for_alternative_cycle(self):
        self.fact("case/doc@1")
        self.plan["packages"]["packA"]["requires"] = [["case/reopen@1"]]
        self.plan["packages"]["journey"]["requires"] = [["case/doc@1"], ["case/pack-a@1"]]
        self.assertEqual(operator.calculate(self.plan)["ungrounded"], ["case/pack-a@1", "case/reopen@1"])
        self.plan["packages"]["journey"]["requires"][1].append("case/pack-b@1")
        self.fact("case/pack-b@1")
        self.assertEqual(operator.calculate(self.plan)["ungrounded"], [])

    def test_acceptance_is_not_execution_and_resources_are_not_edges(self):
        ui = self.plan["packages"]["ui"]
        ui["acceptance"] = [["case/receipt@1"]]
        self.assertIn("ui", operator.calculate(self.plan)["ready"])
        ui["resources"] = ["browser"]
        self.plan["occupied"] = ["browser"]
        self.assertEqual(operator.calculate(self.plan)["blocked"]["ui"]["occupied"], ["browser"])
        self.plan["occupied"] = []
        ui["state"] = "done"
        self.fact("case/ui@1")
        self.assertNotIn("ui", operator.calculate(self.plan)["accepted"])

    def test_structural_impact_without_evidence_change(self):
        before = copy.deepcopy(self.plan)
        self.plan["revision"] = "r2"
        self.plan["packages"]["packA"]["check"] = "verify the changed contract"
        got = operator.impact(before, self.plan)
        self.assertEqual(got["changed_properties"], [])
        self.assertEqual(got["potentially_affected"], ["journey", "packA"])

    def test_missing_authority_and_malformed_graph(self):
        self.plan["packages"]["ui"].pop("authorized")
        self.assertIn("case/ui@1", operator.calculate(self.plan)["unresolved"])
        self.plan["goal"] = [[]]
        with self.assertRaises(ValueError):
            operator.calculate(self.plan)


if __name__ == "__main__":
    unittest.main()
