"""Exercise the read-only operator against real disposable Git histories."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/requirements-clarification/scripts/contract_git_preflight.py"


class ContractGitPreflight(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name) / "repo"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Fixture")
        self.path = "requirements.md"
        self.write(self.path, "REQ-1: latency <= 250 ms\n\nOther context\n")
        self.write("implementation.txt", "base\n")
        self.base = self.commit("baseline")

    def git(self, *args, allowed=(0,)):
        p = subprocess.run(["git", "-C", str(self.repo), *args], text=True, capture_output=True)
        self.assertIn(p.returncode, allowed, p.stderr)
        return p

    def write(self, path, content):
        (self.repo / path).write_text(content)

    def commit(self, message):
        self.git("add", ".")
        self.git("commit", "-qm", message)
        return self.git("rev-parse", "HEAD").stdout.strip()

    def branch(self, name, base):
        self.git("checkout", "-qb", name, base)

    def run_probe(self, candidate, target, *paths, base=None, code=0):
        args = [sys.executable, str(SCRIPT), "--repo", str(self.repo),
                "--base", base or self.base, "--candidate", candidate, "--target", target]
        for path in paths or (self.path,):
            args += ["--path", path]
        before = self.git("status", "--porcelain").stdout
        p = subprocess.run(args, text=True, capture_output=True)
        self.assertEqual(p.returncode, code, p.stderr + p.stdout)
        self.assertEqual(self.git("status", "--porcelain").stdout, before)
        data = json.loads(p.stderr if code == 2 else p.stdout)
        self.assertEqual(data["semantic_acceptance"], "NOT_EVALUATED")
        return data

    def test_unchanged_identity(self):
        self.assertEqual(self.run_probe(self.base, self.base)["paths"][0]["state"], "UNCHANGED")

    def test_candidate_only(self):
        self.branch("c", self.base)
        self.write(self.path, "REQ-1: latency <= 200 ms\n")
        c = self.commit("candidate only")
        self.assertEqual(self.run_probe(c, self.base)["paths"][0]["state"], "CANDIDATE_ONLY")

    def test_clean_text_merge_still_uses_stale_consumer_requirement(self):
        self.branch("c", self.base)
        self.write("implementation.txt", "implementation relies on 250 ms\n")
        c = self.commit("consumer implementation")
        self.branch("t", self.base)
        self.write(self.path, "REQ-1: latency <= 200 ms\n\nOther context\n")
        t = self.commit("target changed accepted contract")
        self.git("merge", "--no-commit", "--no-ff", c)
        self.assertIn("implementation relies on 250 ms", (self.repo / "implementation.txt").read_text())
        self.git("merge", "--abort")
        x = self.run_probe(c, t, code=1)
        self.assertEqual(x["paths"][0]["state"], "TARGET_CHANGED_CONSUMED_SOURCE")

    def test_concurrent_requirement_edits(self):
        self.branch("c", self.base)
        self.write(self.path, "REQ-1: latency <= 180 ms\n\nOther context\n")
        c = self.commit("candidate changes bound")
        self.branch("t", self.base)
        self.write(self.path, "REQ-1: latency <= 200 ms\n\nOther context\n")
        t = self.commit("target changes bound")
        self.assertEqual(self.run_probe(c, t, code=1)["paths"][0]["state"], "CONCURRENT_DELTA")

    def test_clean_same_file_merge_can_need_semantic_reconciliation(self):
        self.write(self.path, "REQ-1: restart permitted on connection\n" + "\n".join(f"Context line {i}" for i in range(10)) + "\nScope: all sessions\n")
        baseline = self.commit("initial expanded requirement")
        self.branch("c", baseline)
        self.write(self.path, (self.repo / self.path).read_text().replace("Scope: all sessions", "Scope: background and foreground sessions"))
        c = self.commit("candidate broadens scope")
        self.branch("t", baseline)
        self.write(self.path, (self.repo / self.path).read_text().replace("restart permitted on connection", "restart permitted only with current authorization"))
        t = self.commit("target tightens authority")
        self.git("merge", "--no-commit", "--no-ff", c)
        self.git("merge", "--abort")
        x = self.run_probe(c, t, base=baseline, code=1)
        self.assertEqual(x["paths"][0]["state"], "CONCURRENT_DELTA")

    def test_converged_identity_distinct_commits(self):
        self.branch("c", self.base)
        self.write(self.path, "REQ-1: latency <= 200 ms\n")
        c = self.commit("candidate")
        self.branch("t", self.base)
        self.write(self.path, "REQ-1: latency <= 200 ms\n")
        t = self.commit("target")
        self.assertNotEqual(c, t)
        self.assertEqual(self.run_probe(c, t)["paths"][0]["state"], "CONVERGED")

    def test_added_and_deleted_contract(self):
        self.branch("c", self.base)
        (self.repo / self.path).unlink()
        self.write("new.md", "REQ-2: new\n")
        c = self.commit("candidate replaces requirement")
        x = self.run_probe(c, self.base, self.path, "new.md")
        self.assertEqual([v["state"] for v in x["paths"]], ["CANDIDATE_ONLY", "CANDIDATE_ONLY"])
        self.assertIsNone(x["paths"][0]["candidate"])
        self.assertIsNone(x["paths"][1]["base"])

    def test_nonancestor_and_missing_ref(self):
        self.branch("c", self.base)
        self.write(self.path, "REQ-1: latency <= 200 ms\n")
        c = self.commit("base not on target history")
        x = self.run_probe(c, self.base, base=c, code=1)
        self.assertFalse(x["base_is_ancestor"]["target"])
        self.run_probe("no-such-commit", self.base, code=2)

    def test_invalid_or_missing_path(self):
        self.run_probe(self.base, self.base, "../requirements.md", code=2)
        self.run_probe(self.base, self.base, "unknown.md", code=2)

    def test_non_fast_forward_race_is_refused(self):
        remote = Path(self.temp.name) / "bare"
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
        self.git("push", "-q", str(remote), f"{self.base}:refs/heads/main")
        self.branch("c", self.base)
        self.write("implementation.txt", "consumer\n")
        c = self.commit("candidate")
        self.branch("t", self.base)
        self.write(self.path, "REQ-1: latency <= 200 ms\n")
        t = self.commit("another accepted increment")
        self.git("push", "-q", str(remote), f"{t}:refs/heads/main")
        self.git("push", str(remote), f"{c}:refs/heads/main", allowed=(1,))
        actual = subprocess.run(["git", "-C", str(remote), "rev-parse", "refs/heads/main"], text=True, capture_output=True, check=True).stdout.strip()
        self.assertEqual(actual, t)
        self.assertEqual(self.run_probe(c, t, code=1)["paths"][0]["state"], "TARGET_CHANGED_CONSUMED_SOURCE")


if __name__ == "__main__":
    unittest.main()
