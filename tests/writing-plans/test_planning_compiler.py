"""Portable compiler controls; fixture is synthetic, not a real release acceptance."""
import importlib
import io
import json
import sys
import tempfile
import types
from contextlib import redirect_stdout, redirect_stderr
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "skills" / "writing-plans" / "scripts"))
from planning_compiler import compile_plan, form_plan
from dependency_kernel import calculate
import dependency_operator


def fixture():
    return json.loads(Path(__file__).with_name("planning_compiler_v227_v1.json").read_text())


def codes(result, severity=None):
    return {d["code"] for d in result["diagnostics"] if severity is None or d["severity"] == severity}


def invalid(spec, expected, *, formation=False):
    r = form_plan(spec) if formation else compile_plan(spec)
    assert r["status"] == "INVALID", r
    assert expected in codes(r, "ERROR"), r
    assert r["snapshot"] is None and r["projection"] is None
    assert all(d["source"] and d["subject"] for d in r["diagnostics"])


def spec():
    r = form_plan(fixture())
    assert r["status"] == "VALID", r
    return r["proposal"]


def fact(prop, *, status="SATISFIED", version="r7"):
    return dict(property=prop, status=status, version=version, ref="fixture receipt:" + prop)


def test_formation_and_independent_join():
    source = fixture()
    before = deepcopy(source)
    r = form_plan(source)
    assert source == before
    assert r["proposal_only"] is True and r["status"] == "VALID"
    assert r == form_plan(source), "deterministic result"
    assert set(r["proposed_packages"]) == {"verify-windows", "verify-linux", "integrate"}
    assert "optional-docs" not in r["proposed_packages"]
    assert set(r["projection"]["ready"]) == {"verify-windows", "verify-linux"}
    assert r["projection"]["blocked"]["integrate"]["requires"] == [
        {"live-chat/windows@r7": "UNKNOWN"}, {"live-chat/linux@r7": "UNKNOWN"}]
    assert not r["diagnostics"]
    assert r["projection"] == calculate(r["snapshot"]), "v1 projection compatibility for resolved declarations"
    formed = r["proposal"]
    win, linux = "live-chat/windows@r7", "live-chat/linux@r7"
    formed["facts"][win] = [fact(win)]
    formed["packages"]["verify-windows"]["state"] = "done"
    r = compile_plan(formed)
    assert r["status"] == "VALID", r
    assert r["projection"]["ready"] == ["verify-linux"]
    formed["facts"][linux] = [fact(linux)]
    formed["packages"]["verify-linux"]["state"] = "done"
    r = compile_plan(formed)
    assert r["status"] == "VALID" and r["projection"]["ready"] == ["integrate"]
    formed["facts"]["live-chat/integrated@r7"] = [fact("live-chat/integrated@r7")]
    formed["packages"]["integrate"]["state"] = "done"
    r = compile_plan(formed)
    assert r["status"] == "VALID" and not r["projection"]["missing_goal"]


def test_coarse_boundary_errors():
    s = spec()
    s["packages"]["verify-windows"]["resources"] = []
    invalid(s, "RESOURCE_CONTRACT_MISMATCH")
    s = spec()
    p = s["packages"]["verify-linux"]
    p.update(owner="win-owner", environment="windows")
    r = compile_plan(s)
    assert {"OWNER_CAPABILITY_MISMATCH", "ENVIRONMENT_CAPABILITY_MISMATCH",
            "ENVIRONMENT_RESOURCE_MISMATCH"} <= codes(r, "ERROR")
    invalid(s, "OWNER_CAPABILITY_MISMATCH")
    s = spec()
    s["packages"]["verify-windows"]["requires"].append(["optional/help@r7"])
    invalid(s, "UNJUSTIFIED_DEPENDENCY")
    s = spec()
    s["packages"]["integrate"]["requires"].pop()
    invalid(s, "MISSING_DEPENDENCY")


def test_selection_and_explicit_alternatives():
    s = spec()
    s["packages"]["verify-windows"]["authority"]["authorized"] = False
    invalid(s, "UNREACHABLE_GOAL")
    s = spec()
    s["packages"]["integrate"]["authority"]["authorized"] = False
    invalid(s, "MISSING_SELECTED_PRODUCER")
    s = spec()
    p = deepcopy(s["packages"]["verify-windows"])
    p["source"] = "fixture distinct alternative assignment"
    s["packages"]["other-windows"] = p
    invalid(s, "UNDECLARED_ALTERNATIVE_PRODUCERS")
    s["properties"]["live-chat/windows@r7"]["alternatives"] = ["verify-windows", "other-windows"]
    r = compile_plan(s)
    assert r["status"] == "VALID" and "SHARED_RESOURCE" in codes(r, "WARNING")
    s["packages"]["verify-windows"]["authority"]["authorized"] = False
    r = compile_plan(s)
    assert r["status"] == "VALID" and "other-windows" in r["projection"]["ready"]


def test_authority_capability_and_action_site():
    s = spec()
    s["packages"]["verify-windows"]["owner"] = "unknown"
    invalid(s, "UNKNOWN_OWNER")
    s = spec()
    s["packages"]["verify-linux"]["environment"] = "windows"
    invalid(s, "OWNER_ENVIRONMENT_MISMATCH")
    s = spec()
    s["packages"]["integrate"]["action"] = "unsupported"
    invalid(s, "UNSUPPORTED_ACTION")
    s = spec()
    s["packages"]["integrate"]["authority"].pop("ref")
    invalid(s, "MISSING_AUTHORITY")
    # Same eligible owner, same capabilities, only action locality is wrong.
    s = spec()
    s["actions"]["join"]["environments"] = ["git"]
    s["environments"]["second"] = deepcopy(s["environments"]["git"])
    s["owners"]["integrator"]["environments"].append("second")
    s["packages"]["integrate"]["environment"] = "second"
    invalid(s, "ACTION_ENVIRONMENT_MISMATCH")
    s = spec()
    s["actions"]["win-check"]["writes"].append("integration:git")
    invalid(s, "UNPROTECTED_WRITE")
    s = spec()
    s["actions"]["win-check"]["reads"].append("optional/help@r7")
    invalid(s, "UNDECLARED_READ_PREREQUISITE")


def test_evidence_version_and_conflict():
    s = spec()
    s["facts"]["source/candidate@r7"][0]["version"] = "r6"
    invalid(s, "EVIDENCE_VERSION_MISMATCH")
    s = spec()
    s["facts"]["source/candidate@r7"].append(fact("source/candidate@r7", status="UNSATISFIED"))
    invalid(s, "EVIDENCE_CONFLICT")
    s = spec()
    s["packages"]["verify-windows"]["consumed"] = ["missing evidence"]
    invalid(s, "UNKNOWN_CONSUMED_EVIDENCE")
    s = spec()
    s["facts"] = {}
    r = compile_plan(s)
    assert r["status"] == "VALID" and "EXTERNAL_INPUT_OPEN" in codes(r, "WARNING")
    assert not r["projection"]["ready"]


def test_resource_occupancy_not_false_dependency():
    s = spec()
    s["occupied"] = ["belfast:test-window"]
    r = compile_plan(s)
    assert r["status"] == "VALID" and r["projection"]["ready"] == ["verify-linux"]
    s = spec()
    s["packages"]["other-windows"] = deepcopy(s["packages"]["verify-windows"])
    s["properties"]["live-chat/windows@r7"]["alternatives"] = ["verify-windows", "other-windows"]
    s["packages"]["verify-windows"]["state"] = "running"
    s["packages"]["other-windows"]["state"] = "running"
    invalid(s, "RESOURCE_CONFLICT")


def test_proof_not_execution_and_or_cycle():
    s = spec()
    p = s["packages"]["verify-windows"]
    a = s["actions"]["win-check"]
    a.update(requires=[], reads=[], acceptance=[["source/candidate@r7"]])
    p.update(requires=[], acceptance=[["source/candidate@r7"]])
    s["facts"] = {}
    r = compile_plan(s)
    assert r["status"] == "VALID" and "verify-windows" in r["projection"]["ready"]
    # Closed cycle with a viable explicit OR route is not a blocked goal.
    s = spec()
    s["decompositions"] = {}
    s["goal"] = [["live-chat/windows@r7", "optional/help@r7"]]
    for name, aid, other in (("verify-windows", "win-check", "live-chat/linux@r7"),
                              ("verify-linux", "linux-check", "live-chat/windows@r7")):
        s["packages"][name]["requires"] = [[other]]
        s["actions"][aid]["requires"] = [[other]]
        s["actions"][aid]["reads"] = [other]
    r = compile_plan(s)
    assert r["status"] == "VALID" and "UNREACHABLE_ALTERNATIVE" in codes(r, "WARNING")
    assert r["projection"]["ready"] == ["optional-docs"]
    s["goal"] = [["live-chat/windows@r7"]]
    invalid(s, "UNREACHABLE_GOAL")


def test_parent_coverage_and_simple():
    s = spec()
    s["decompositions"]["generic-integrate"]["children"].remove("integrate")
    invalid(s, "DECOMPOSITION_GOAL_UNCOVERED")
    s = spec()
    s["decompositions"]["generic-integrate"]["children"].append("generic-integrate")
    invalid(s, "DECOMPOSITION_CYCLE")
    simple = dict(contract_version=1, revision="s", source="fixture simple edit", mode="simple")
    r = compile_plan(simple)
    assert r["status"] == "NOT_APPLICABLE" and r["snapshot"] is None
    r = form_plan(simple)
    assert r["status"] == "NOT_APPLICABLE" and r["proposed_packages"] == {}
    simple["goal"] = [["x"]]
    invalid(simple, "MODE_CONFLICT")
    s = fixture()
    s["bindings"]["verify-windows"]["resources"] = []
    invalid(s, "FORMATION_BINDING_CONFLICT", formation=True)
    s = fixture()
    s["bindings"]["verify-windows"]["action"] = "unsupported"
    invalid(s, "UNSUPPORTED_ACTION", formation=True)



def call_cli(*args, stdin=""):
    stdout, stderr = io.StringIO(), io.StringIO()
    previous_argv, previous_stdin = sys.argv, sys.stdin
    try:
        sys.argv = ["dependency_operator.py", *args]
        sys.stdin = io.StringIO(stdin)
        with redirect_stdout(stdout), redirect_stderr(stderr):
            try:
                dependency_operator.main()
                rc = 0
            except SystemExit as exc:
                rc = exc.code
    finally:
        sys.argv, sys.stdin = previous_argv, previous_stdin
    return rc, stdout.getvalue(), stderr.getvalue()


def test_readonly_cli_form_compile_and_invalid():
    original = fixture()
    rc, out, err = call_cli("form", "-", stdin=json.dumps(original))
    assert rc == 0 and not err
    formed = json.loads(out)
    assert formed == form_plan(original)
    rc, out, err = call_cli("compile", "-", stdin=json.dumps(formed["proposal"]))
    assert rc == 0 and not err and json.loads(out) == compile_plan(formed["proposal"])
    bad = deepcopy(formed["proposal"])
    bad["packages"]["verify-windows"]["owner"] = "unknown"
    rc, out, _ = call_cli("compile", "-", stdin=json.dumps(bad))
    assert rc == 2 and "UNKNOWN_OWNER" in codes(json.loads(out), "ERROR")
    rc, out, err = call_cli("compile", "-", stdin='{"revision":"a","revision":"b"}')
    assert rc == 2 and not out and "duplicate key" in err
    rc, out, err = call_cli("form", "-", "--expect-revision", "r1", stdin=json.dumps(original))
    assert rc == 2 and not out and "normalized JSON only" in err


def test_legacy_file_entrypoints():
    # Real CLI file reads. Reuse legacy snapshot and graph-free Markdown contracts.
    # No existing plan or task store is touched; only disposable fixture files.
    formed = form_plan(fixture())
    snapshot = formed["snapshot"]
    with tempfile.TemporaryDirectory() as folder:
        legacy = Path(folder) / "legacy.json"
        legacy.write_text(json.dumps(snapshot), encoding="utf-8")
        rc, out, err = call_cli("validate", str(legacy))
        assert rc == 0 and not err and json.loads(out) == calculate(snapshot)
        rc, out, err = call_cli("ready", str(legacy))
        assert rc == 0 and not err and json.loads(out) == calculate(snapshot)
        prose = Path(folder) / "simple.md"
        prose.write_text("# Simple edit\nPerform the existing authorized edit.\n", encoding="utf-8")
        for operation in ("validate", "ready", "critical-path"):
            rc, out, err = call_cli(operation, str(prose))
            assert rc == 0 and not err and json.loads(out)["status"] == "NOT_APPLICABLE"



def test_package_safe_source_import():
    # Actual Python package resolution from the same two unmodified source files.
    # Ensure no accidental use of the already imported top-level dependency kernel.
    package = "_livingware_portable_planning_test"
    namespace = types.ModuleType(package)
    namespace.__path__ = [str(ROOT / "skills" / "writing-plans" / "scripts")]
    assert package not in sys.modules
    sys.modules[package] = namespace
    try:
        portable = importlib.import_module(package + ".planning_compiler")
        kernel = importlib.import_module(package + ".dependency_kernel")
        assert portable.calculate is kernel.calculate and portable.calculate is not calculate
        assert portable.form_plan(fixture()) == form_plan(fixture())
    finally:
        for name in (package + ".planning_compiler", package + ".dependency_kernel", package):
            sys.modules.pop(name, None)


def run_tests():
    tests = [test_formation_and_independent_join, test_coarse_boundary_errors,
             test_selection_and_explicit_alternatives, test_authority_capability_and_action_site,
             test_evidence_version_and_conflict, test_resource_occupancy_not_false_dependency,
             test_proof_not_execution_and_or_cycle, test_parent_coverage_and_simple,
             test_readonly_cli_form_compile_and_invalid, test_legacy_file_entrypoints,
             test_package_safe_source_import]
    for test in tests:
        test()
    print(f"Planning compiler v1: {len(tests)} control families PASS (synthetic fixture; no execution)")


if __name__ == "__main__":
    run_tests()
