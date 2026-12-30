#!/usr/bin/env python3
"""Advisory projection checker. Never runs, hashes artifact bytes, authorizes, or skips a guard.

Input JSON is projected from the existing owner/runner's observed evidence,
not an authority or independent verification of user-supplied booleans.
"""
import hashlib
import json
import re
import sys

BASIS_KEYS = {"source", "config", "dependencies", "fixture", "environment",
              "acceptance", "runner", "authority"}
RUN_IDENTITY = ("run_id", "task_ref", "owner_ref", "candidate_ref", "entry_ref", "platform")
BOUNDARIES = ("mutable", "untrusted", "immutable_verified")
METRIC_STAGES = {"scan", "hash", "copy", "install", "cache_verify", "build",
                 "preflight", "test", "other"}
COUNTERS = {"cpu_ns", "bytes_read", "bytes_written", "files_read",
            "hash_calls", "copies"}


def nonblank(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def basis(value):
    return isinstance(value, dict) and set(value) == BASIS_KEYS and all(
        nonblank(v) for v in value.values())


def oid(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) and any(
        c != "0" for c in value)


def manifest_members(items, platform):
    """Logical manifest paths only, not a native filesystem resolver."""
    if not isinstance(items, list) or not items or platform not in ("windows", "posix"):
        raise ValueError("nonempty actual manifest membership required")
    result = {}
    seen = set()
    for item in items:
        if not isinstance(item, dict) or set(item) != {"path", "role"}:
            raise ValueError("explicit path and role required")
        path, role = item["path"], item["role"]
        if not nonblank(path) or not nonblank(role) or "\\" in path or ":" in path or "\x00" in path:
            raise ValueError("invalid logical manifest member")
        parts = path.split("/")
        if any(not p or p in (".", "..") or p != p.strip() for p in parts):
            raise ValueError("ambiguous manifest member")
        if platform == "windows" and any(p.endswith((".", " ")) for p in parts):
            raise ValueError("ambiguous Windows manifest member")
        canonical = path.casefold() if platform == "windows" else path
        if canonical in seen:
            raise ValueError("duplicate or aliased manifest member")
        seen.add(canonical)
        result[path] = role
    return result


def member_digest(members):
    """Fingerprint the logical manifest projection, not any file content."""
    return hashlib.sha256(json.dumps(members, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def required_ids(value):
    if not isinstance(value, list) or not all(nonblank(v) for v in value) or len(set(value)) != len(value):
        raise ValueError("explicit frozen required claim IDs required")
    return set(value)


def classify_claim(claim, run):
    """Return a reuse disposition, never acceptance or a delegated decision."""
    prior = claim.get("prior")
    if not isinstance(prior, dict) or prior.get("result") != "PASS":
        return "CHECK_CURRENT"
    if prior.get("receipt_verified") is not True or not nonblank(prior.get("receipt_ref")):
        return "CHECK_CURRENT"
    if (prior.get("claim_id") != claim["claim_id"] or prior.get("kind") != claim["kind"]
            or prior.get("basis") != claim["basis"]):
        return "CHECK_CURRENT"
    if claim["kind"] == "check":
        return "REUSE_APPLICABLE"
    current = claim.get("artifact")
    old = prior.get("artifact")
    if not isinstance(current, dict) or not isinstance(old, dict):
        return "CHECK_CURRENT"
    if current.get("boundary") not in BOUNDARIES or old.get("boundary") not in BOUNDARIES:
        return "CHECK_CURRENT"
    digest = current.get("sha256")
    if not oid(digest) or old.get("sha256") != digest:
        return "CHECK_CURRENT"
    custody = current.get("custody_ref")
    if not nonblank(custody) or old.get("custody_ref") != custody:
        return "CHECK_CURRENT"
    if (current.get("boundary") == "immutable_verified"
            and old.get("boundary") == "immutable_verified"
            and current.get("immutable_custody_verified") is True
            and old.get("seal_verified") is True
            and nonblank(old.get("seal_ref"))):
        return "REUSE_SEALED"
    # A mutable/untrusted path (or loss of immutable custody) needs an actual
    # current verification, not a path/size/mtime token or old digest claim.
    verified = prior.get("current_verification")
    expected = {k: run[k] for k in RUN_IDENTITY}
    expected.update(claim_id=claim["claim_id"], basis=claim["basis"],
                    sha256=digest, custody_ref=custody, boundary=current["boundary"],
                    receipt_ref=prior["receipt_ref"])
    if (current.get("current_integrity_verified") is True
            and old.get("verified_run_id") == run["run_id"]
            and old["boundary"] == current["boundary"]
            and isinstance(verified, dict) and verified.get("verified") is True
            and all(verified.get(k) == v for k, v in expected.items())):
        return "CURRENTLY_VERIFIED"
    return "CHECK_CURRENT"


def summarize_metrics(rows):
    """Compute union and multiplicity excess, not time with concurrent stages."""
    if not isinstance(rows, list):
        raise ValueError("metrics must be an array")
    if not rows:
        return {"wall_ns": None, "covered_ns": None, "overlap_ns": None, "gap_ns": None}
    intervals = []
    clocks = set()
    for r in rows:
        if not isinstance(r, dict) or r.get("stage") not in METRIC_STAGES or not nonblank(r.get("clock_ref")):
            raise ValueError("invalid stage/clock")
        start, end = r.get("start_ns"), r.get("end_ns")
        if type(start) is not int or type(end) is not int or not 0 <= start <= end:
            raise ValueError("invalid measured interval")
        for key in COUNTERS:
            value = r.get(key)
            if value is not None and (type(value) is not int or value < 0):
                raise ValueError("invalid measured counter")
        intervals.append((start, end))
        clocks.add(r["clock_ref"])
    if len(clocks) != 1:
        raise ValueError("cannot merge different clock domains")
    intervals.sort()
    lo, hi = intervals[0]
    left, right = lo, hi
    union = 0
    for a, b in intervals[1:]:
        if a > hi:
            union += hi - lo
            lo, hi = a, b
        else:
            hi = max(hi, b)
        right = max(right, b)
    union += hi - lo
    span = right - left
    return {"wall_ns": span, "covered_ns": union,
            "overlap_ns": sum(b - a for a, b in intervals) - union,
            "gap_ns": span - union}


def decide(payload):
    def hold(reason):
        return {"action": "HOLD", "reason": reason, "claims": {}}

    if not isinstance(payload, dict):
        return hold("invalid owner projection")
    run, probe = payload.get("run"), payload.get("preflight")
    if not isinstance(run, dict) or not isinstance(probe, dict):
        return hold("missing current run or preflight")
    if not all(nonblank(run.get(k)) for k in RUN_IDENTITY) or not basis(run.get("basis")):
        return hold("missing run identity or dependency basis")
    if run["owner_ref"].casefold() in ("unknown", "unassigned") or run.get("exclusive_owner_verified") is not True:
        return hold("exclusive execution ownership not established")
    if run.get("effect_state") != "not_started":
        return hold("existing or uncertain expensive effect; reconcile at owner")
    if (any(probe.get(k) != run.get(k) for k in RUN_IDENTITY)
            or probe.get("basis") != run["basis"] or not nonblank(probe.get("receipt_ref"))
            or probe.get("result") != "PASS" or probe.get("actual_entry_executed") is not True
            or probe.get("receipt_verified") is not True
            or probe.get("no_consequential_effect_verified") is not True
            or probe.get("same_count_wrong_member_rejected") is not True
            or not nonblank(probe.get("membership_negative_receipt_ref"))):
        return hold("current actual entry-point preflight is absent, stale or failed")
    try:
        expected = manifest_members(run.get("expected_members"), run.get("platform"))
        observed = manifest_members(probe.get("observed_members"), run.get("platform"))
        digest = member_digest(expected)
        if run.get("expected_members_digest") != digest or probe.get("expected_members_digest") != digest:
            return hold("authoritative expected membership digest mismatch")
        frozen = required_ids(run.get("required_claim_ids"))
        if required_ids(probe.get("required_claim_ids")) != frozen:
            return hold("preflight required claim frontier differs")
    except ValueError as exc:
        return hold(str(exc))
    try:
        stats = summarize_metrics(payload.get("metrics", []))
    except ValueError as exc:
        # Telemetry is not a new launch gate; malformed measurements are not evidence.
        stats = {"wall_ns": None, "covered_ns": None, "overlap_ns": None, "gap_ns": None,
                 "unverified": str(exc)}
    if expected != observed:
        return hold("manifest path/role membership differs; count equality is insufficient")
    entries = payload.get("claims")
    if not isinstance(entries, list):
        return hold("missing claim frontier")
    results = {}
    required_missing = False
    actual_required = set()
    for claim in entries:
        if (not isinstance(claim, dict) or not nonblank(claim.get("claim_id"))
                or claim["claim_id"] in results or not basis(claim.get("basis"))
                or claim.get("kind") not in ("check", "artifact")
                or type(claim.get("required_before_run")) is not bool):
            return hold("invalid or duplicate claim identity")
        disposition = classify_claim(claim, run)
        results[claim["claim_id"]] = disposition
        if claim["required_before_run"]:
            actual_required.add(claim["claim_id"])
            required_missing |= disposition == "CHECK_CURRENT"
    if actual_required != frozen:
        return hold("required claim frontier omitted or downgraded")
    return {"action": "HOLD" if required_missing else "READY_FOR_OWNER_RECHECK",
            "reason": "required pre-run claim needs current verification" if required_missing else
                      "advisory frontier; recheck protected owner/runner gates before execution",
            "claims": results, "metrics": stats}


def main():
    try:
        result = decide(json.load(sys.stdin))
    except (ValueError, TypeError, KeyError):
        result = {"action": "HOLD", "reason": "invalid input", "claims": {}}
    print(json.dumps(result, sort_keys=True))
    return 2 if result["action"] == "HOLD" else 0


if __name__ == "__main__":
    sys.exit(main())
