import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
OP = ROOT / "skills/writing-plans/scripts/dependency_operator.py"
MARKER = "<!-- livingware-dependencies: sqlite -->\n"


class SQLiteRecovery(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.plan = self.root / "pilot.md"
        self.plan.write_text(MARKER)
        self.db = self.plan.with_suffix(".deps.sqlite3")
        self.source = Path(__file__).with_name("dependency-fixture.json")
        self.change = self.root / "change.json"

    def call(self, op, *args, status=0, plan=None):
        done = subprocess.run([sys.executable, str(OP), op, str(plan or self.plan), *args],
                              capture_output=True, text=True, check=False)
        self.assertEqual(done.returncode, status, done.stderr)
        return json.loads(done.stdout) if status == 0 else done.stderr

    def update(self, package, rev, change, status=0):
        self.change.write_text(json.dumps(change))
        return self.call("transition", "--package", package, "--expect-revision", rev,
                         "--change", str(self.change), status=status)

    @staticmethod
    def fact(prop):
        return {prop: [{"property": prop, "status": "SATISFIED", "ref": "fixture:" + prop}]}

    def test_prose_plan_has_no_computed_readiness(self):
        self.plan.write_text("# Pilot\n1. Prepare\n2. Verify\n")
        for op in ("validate", "ready"):
            result = self.call(op)
            self.assertEqual(result["status"], "NOT_APPLICABLE")
            self.assertNotIn("ready", result)
        self.assertFalse(self.db.exists())
        self.call("ready", "--package", "ui", status=2)
        for broken in ("```livingware-dependencies\n{", "<!-- livingware-dependencies: sql -->", ""):
            self.plan.write_text(broken)
            self.call("validate", status=2)
            self.call("ready", status=2)

    def test_transactional_restart_and_no_blind_retry(self):
        seed = self.call("init", "--from", str(self.source))
        self.assertEqual(seed, self.call("ready", plan=self.source))
        ui = self.update("ui", seed["revision"], {"state": "running"})
        error = self.update("ui", ui["revision"], {"state": "done"}, status=2)
        self.assertIn("requires qualified evidence", error)
        done = self.update("ui", ui["revision"], {"state": "done", "facts": {
            **self.fact("case/ui@1"), **self.fact("case/doc@1"), **self.fact("case/pack-b@1")}})
        self.assertEqual(done["ready"], ["journey"])
        self.assertIn("stale", self.update("journey", ui["revision"], {"state": "running"}, status=2))
        active = self.update("journey", done["revision"], {"state": "running",
                                                         "consumed": ["fixture:case/doc@1"]})
        # Abruptly interrupt a separate writer after updating one row before COMMIT.
        aborted = subprocess.run([sys.executable, "-c", """
import os, sqlite3, sys
db = sqlite3.connect(sys.argv[1])
db.execute('BEGIN IMMEDIATE')
db.execute("UPDATE packages SET payload='{}' WHERE name='journey'")
os._exit(42)
""", str(self.db)])
        self.assertEqual(aborted.returncode, 42)
        resumed = self.call("resume")
        self.assertEqual(resumed["revision"], active["revision"])
        self.assertEqual(resumed["accepted"], ["ui"])
        self.assertEqual(resumed["reconcile_before_retry"], ["journey"])
        self.assertFalse(resumed["ready"])
        self.assertIn("read back interrupted effects", self.update(
            "journey", resumed["revision"], {"state": "pending"}, status=2))
        verified = self.update("journey", resumed["revision"],
                               {"state": "done", "facts": self.fact("case/reopen@1")})
        self.assertEqual(verified["accepted"], ["journey", "ui"])
        self.assertFalse(verified["missing_goal"])
        keep = self.call("snapshot")
        self.assertEqual(keep["packages"]["journey"]["consumed"], ["fixture:case/doc@1"])

    def test_missing_store_or_second_source_fails_closed(self):
        self.call("ready", status=2)
        self.assertFalse(self.db.exists())
        self.call("init", "--from", str(self.source))
        self.call("init", "--from", str(self.source), status=2)
        self.plan.write_text(MARKER + "```livingware-dependencies\n{}\n```\n")
        self.assertIn("must not also contain", self.call("ready", status=2))

    def test_running_state_excludes_overlapping_resource_and_replan_preserves_custody(self):
        data = json.loads(self.source.read_text())
        data["goal"].append(["case/decoy@1"])
        for pkg in ("ui", "decoy"):
            data["packages"][pkg]["resources"] = ["shared"]
        draft = self.root / "draft.json"
        draft.write_text(json.dumps(data))
        seed = self.call("init", "--from", str(draft))
        active = self.update("ui", seed["revision"], {"state": "running"})
        self.assertNotIn("decoy", active["ready"])
        self.assertIn("task is not authorized and dependency-ready", self.update(
            "decoy", active["revision"], {"state": "running"}, status=2))
        args = ["--from", str(draft), "--expect-revision", active["revision"]]
        self.assertIn("preserve recorded state", self.call("replace", *args, status=2))
        data = self.call("snapshot")
        data["packages"]["decoy"]["resources"] = ["independent"]
        draft.write_text(json.dumps(data))
        self.assertIn("decoy", self.call("replace", *args)["ready"])
        self.assertEqual(self.call("resume")["reconcile_before_retry"], ["ui"])
