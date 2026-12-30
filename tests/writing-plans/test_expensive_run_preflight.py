"""Deterministic source/entry-point preflight and cache receipt controls."""
import copy
import importlib.util
import hashlib
import os
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills/executing-plans/scripts/expensive_run_preflight.py"
SPEC = importlib.util.spec_from_file_location("preflight", SCRIPT)
P = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


def fixture():
    basis = {key: f"verified:{key}" for key in P.BASIS_KEYS}
    members = [{"path": "db/a.sqlite", "role": "identity"},
               {"path": "db/b.sqlite", "role": "workspace"}]
    run = dict(run_id="run1", task_ref="task", owner_ref="owner",
               candidate_ref="candidate", entry_ref="actual acceptance entry",
               basis=basis, exclusive_owner_verified=True, effect_state="not_started",
               platform="windows", expected_members=members,
               expected_members_digest=P.member_digest(P.manifest_members(members, "windows")),
               required_claim_ids=["unchanged", "seal"])
    probe = dict(**{k:run[k] for k in P.RUN_IDENTITY}, basis=copy.deepcopy(basis),
                 expected_members_digest=run["expected_members_digest"],
                 required_claim_ids=list(run["required_claim_ids"]), receipt_ref="actual probe",
                 result="PASS", actual_entry_executed=True, receipt_verified=True,
                 no_consequential_effect_verified=True, same_count_wrong_member_rejected=True,
                 membership_negative_receipt_ref="prior equivalent exact fixture negative",
                 observed_members=list(reversed(copy.deepcopy(members))))
    check = dict(claim_id="unchanged", kind="check", basis=copy.deepcopy(basis),
                 required_before_run=True)
    check["prior"] = dict(claim_id="unchanged", kind="check", result="PASS",
                          receipt_verified=True, receipt_ref="old accepted check",
                          basis=copy.deepcopy(basis))
    artifact = dict(claim_id="seal", kind="artifact", basis=copy.deepcopy(basis),
                    required_before_run=True, artifact=dict(sha256="a"*64,
                    custody_ref="immutable owner namespace", boundary="immutable_verified",
                    immutable_custody_verified=True))
    artifact["prior"] = dict(claim_id="seal", kind="artifact", result="PASS",
                            receipt_verified=True, receipt_ref="old seal", basis=copy.deepcopy(basis),
                            artifact=dict(sha256="a"*64, custody_ref="immutable owner namespace",
                                          boundary="immutable_verified", seal_verified=True,
                                          seal_ref="verified full content manifest", verified_run_id="past"))
    return dict(run=run, preflight=probe, claims=[check, artifact])


def test_actual_cli_and_valid_frontier():
    f = fixture()
    run = subprocess.run([sys.executable, str(SCRIPT)], input=json.dumps(f),
                         text=True, capture_output=True, check=True)
    result = json.loads(run.stdout)
    assert result["action"] == "READY_FOR_OWNER_RECHECK"
    assert result["claims"] == {"unchanged": "REUSE_APPLICABLE", "seal": "REUSE_SEALED"}
    assert result["metrics"]["wall_ns"] is None


def test_same_count_wrong_role_path_and_duplicate_denied():
    for observed in ([{"path": "db/a.sqlite", "role": "identity"}, {"path": "db/c.sqlite", "role": "workspace"}],
                     [{"path": "db/a.sqlite", "role": "workspace"}, {"path": "db/b.sqlite", "role": "identity"}],
                     [{"path": "db/a.sqlite", "role": "identity"}, {"path": "DB/A.sqlite", "role": "workspace"}],
                     [{"path": "db/a.sqlite", "role": "identity"}, {"path": "db/../b.sqlite", "role": "workspace"}]):
        f = fixture()
        f["preflight"]["observed_members"] = observed
        result = P.decide(f)
        assert result["action"] == "HOLD"
    f = fixture()
    f["preflight"]["observed_members"][0]["path"] = "wrong"
    run = subprocess.run([sys.executable, str(SCRIPT)], input=json.dumps(f), text=True, capture_output=True)
    assert run.returncode == 2 and json.loads(run.stdout)["action"] == "HOLD"


def test_real_disposable_topology_and_same_size_mutation():
    with tempfile.TemporaryDirectory(prefix="artifact-preflight-") as temp:
        root = Path(temp)
        db = root / "db"
        db.mkdir()
        (db / "a.sqlite").write_text("identity", encoding="utf-8")
        (db / "b.sqlite").write_text("workspace", encoding="utf-8")
        def observe():
            return [{"path": p.relative_to(root).as_posix(),
                     "role": p.read_text(encoding="utf-8")}
                    for p in sorted(db.iterdir())]
        f = fixture()
        f["preflight"]["observed_members"] = observe()
        assert P.decide(f)["action"] == "READY_FOR_OWNER_RECHECK"
        (db / "b.sqlite").rename(db / "c.sqlite")
        f["preflight"]["observed_members"] = observe()
        assert len(f["preflight"]["observed_members"]) == len(f["run"]["expected_members"])
        assert P.decide(f)["action"] == "HOLD"
        # A same-size file replacement with restored timestamp must not inherit
        # an old integrity result, even if the filesystem path still matches.
        payload = root / "payload"
        payload.write_bytes(b"original")
        stamp = payload.stat()
        digest = hashlib.sha256(payload.read_bytes()).hexdigest()
        f = fixture()
        a = f["claims"][1]
        a["artifact"].update(boundary="mutable", sha256=digest)
        a["prior"]["artifact"].update(sha256=digest, boundary="mutable")
        assert P.decide(f)["action"] == "HOLD"
        payload.write_bytes(b"mutated!")
        os.utime(payload, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
        assert payload.stat().st_size == stamp.st_size
        assert payload.stat().st_mtime_ns == stamp.st_mtime_ns
        a["artifact"].update(sha256=hashlib.sha256(payload.read_bytes()).hexdigest(),
                             current_integrity_verified=True)
        assert P.decide(f)["claims"]["seal"] == "CHECK_CURRENT"


def test_owner_and_actual_entry_receipt_required():
    for key, value in (("run_id", "other"), ("entry_ref", "different tool"), ("result", "FAIL"),
                       ("actual_entry_executed", False), ("receipt_verified", False),
                       ("no_consequential_effect_verified", False),
                       ("same_count_wrong_member_rejected", False),
                       ("membership_negative_receipt_ref", "")):
        f = fixture()
        f["preflight"][key] = value
        assert P.decide(f)["action"] == "HOLD", key
    for key, value in (("owner_ref", "unknown"), ("owner_ref", "   "),
                       ("exclusive_owner_verified", False), ("effect_state", "unknown"),
                       ("effect_state", "completed"), ("effect_state", "running")):
        f = fixture()
        f["run"][key] = value
        assert P.decide(f)["action"] == "HOLD", key
    f = fixture()
    f["run"]["basis"]["environment"] = "new"
    assert P.decide(f)["action"] == "HOLD"


def test_frozen_run_membership_and_required_frontier_identity():
    for key in P.RUN_IDENTITY:
        f = fixture()
        f["run"][key] = "posix" if key == "platform" else "another"
        assert P.decide(f)["action"] == "HOLD", key
    f = fixture()
    f["run"]["expected_members"][0]["path"] = "different"
    f["preflight"]["observed_members"] = copy.deepcopy(f["run"]["expected_members"])
    assert P.decide(f)["action"] == "HOLD"  # unchanged verified membership identity
    f = fixture()
    f["preflight"]["expected_members_digest"] = "b"*64
    assert P.decide(f)["action"] == "HOLD"
    for change in ("omit", "downgrade", "missing_frozen", "changed_frozen", "duplicate_frozen"):
        f = fixture()
        if change == "omit":
            f["claims"] = []
        elif change == "downgrade":
            f["claims"][0]["required_before_run"] = False
        elif change == "missing_frozen":
            del f["run"]["required_claim_ids"]
        elif change == "changed_frozen":
            f["run"]["required_claim_ids"] = []
        else:
            f["run"]["required_claim_ids"] = ["seal", "seal"]
        assert P.decide(f)["action"] == "HOLD", change
    f = fixture()
    f["claims"] = []
    f["run"]["required_claim_ids"] = []
    f["preflight"]["required_claim_ids"] = []
    assert P.decide(f)["action"] == "READY_FOR_OWNER_RECHECK"


def test_impact_frontier_retains_independent_evidence():
    for key in P.BASIS_KEYS:
        f = fixture()
        f["claims"][0]["basis"][key] = "changed"
        result = P.decide(f)
        assert result["action"] == "HOLD" and result["claims"] == {"unchanged": "CHECK_CURRENT", "seal": "REUSE_SEALED"}
        f["claims"][0]["required_before_run"] = False
        assert P.decide(f)["action"] == "HOLD"  # cannot downgrade the frozen frontier
        # An independently authorized new scope must freeze its actual frontier in both records.
        f["run"]["required_claim_ids"] = ["seal"]
        f["preflight"]["required_claim_ids"] = ["seal"]
        result = P.decide(f)
        assert result["action"] == "READY_FOR_OWNER_RECHECK" and result["claims"]["unchanged"] == "CHECK_CURRENT"
    f = fixture()
    f["claims"][0]["prior"]["claim_id"] = "other"
    assert P.decide(f)["action"] == "HOLD"


def test_cache_custody_and_current_verification_required():
    for key, value in (("sha256", "b"*64), ("custody_ref", "elsewhere"),
                       ("immutable_custody_verified", False), ("boundary", "mutable"),
                       ("boundary", "untrusted")):
        f = fixture()
        f["claims"][1]["artifact"][key] = value
        assert P.decide(f)["claims"]["seal"] == "CHECK_CURRENT", key
    f = fixture()
    a = f["claims"][1]
    a["artifact"].update(boundary="mutable", current_integrity_verified=True)
    assert P.decide(f)["action"] == "HOLD"  # old run receipt is not current verification
    a["prior"]["artifact"].update(verified_run_id="run1", boundary="mutable")
    assert P.decide(f)["action"] == "HOLD"  # boolean and current run ID still insufficient
    proof = {k:f["run"][k] for k in P.RUN_IDENTITY}
    proof.update(claim_id=a["claim_id"], basis=copy.deepcopy(a["basis"]),
                 sha256=a["artifact"]["sha256"], custody_ref=a["artifact"]["custody_ref"],
                 boundary="mutable", receipt_ref=a["prior"]["receipt_ref"], verified=True)
    a["prior"]["current_verification"] = proof
    assert P.decide(f)["claims"]["seal"] == "CURRENTLY_VERIFIED"
    for key in tuple(proof):
        bad = copy.deepcopy(f)
        bad["claims"][1]["prior"]["current_verification"][key] = "invalid"
        assert P.decide(bad)["action"] == "HOLD", key
    bad = copy.deepcopy(f)
    bad["claims"][1]["prior"]["artifact"]["boundary"] = "unknown"
    assert P.decide(bad)["action"] == "HOLD"
    a["artifact"]["current_integrity_verified"] = False
    assert P.decide(f)["action"] == "HOLD"
    f = fixture()
    a = f["claims"][1]
    a["prior"]["artifact"]["seal_verified"] = False
    assert P.decide(f)["action"] == "HOLD"


def test_measured_overlap_not_additive_and_invalid_clock():
    f = fixture()
    f["metrics"] = [
        dict(stage="scan", clock_ref="monotonic", start_ns=0, end_ns=10, files_read=7),
        dict(stage="hash", clock_ref="monotonic", start_ns=3, end_ns=12, bytes_read=100, cpu_ns=None),
        dict(stage="install", clock_ref="monotonic", start_ns=20, end_ns=25)]
    assert P.decide(f)["metrics"] == {"wall_ns": 25, "covered_ns": 17, "overlap_ns": 7, "gap_ns": 8}
    # Three identical intervals: multiplicity excess 20, not concurrent wall duration 10.
    triple = [dict(stage=stage, clock_ref="mono", start_ns=0, end_ns=10)
              for stage in ("scan", "hash", "copy")]
    assert P.summarize_metrics(triple) == {"wall_ns": 10, "covered_ns": 10, "overlap_ns": 20, "gap_ns": 0}
    f["metrics"][1]["clock_ref"] = "other"
    assert P.decide(f)["metrics"]["wall_ns"] is None
    assert P.decide(f)["action"] == "READY_FOR_OWNER_RECHECK"
    f["metrics"][1]["clock_ref"] = "monotonic"
    f["metrics"][1]["hash_calls"] = -1
    assert P.decide(f)["metrics"]["wall_ns"] is None


if __name__ == "__main__":
    test_actual_cli_and_valid_frontier()
    test_same_count_wrong_role_path_and_duplicate_denied()
    test_real_disposable_topology_and_same_size_mutation()
    test_owner_and_actual_entry_receipt_required()
    test_frozen_run_membership_and_required_frontier_identity()
    test_impact_frontier_retains_independent_evidence()
    test_cache_custody_and_current_verification_required()
    test_measured_overlap_not_additive_and_invalid_clock()
    print("8 expensive artifact preflight and evidence frontier tests passed")
