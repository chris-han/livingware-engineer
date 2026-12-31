#!/usr/bin/env python3
"""Advisory, stateless worktree disposition; never reads/writes Git or authorizes removal.

Input: {"record": {...}, "observed": {...}} on stdin. Fields are projections of the
existing authoritative owner and independently observed native state, not a ledger.
"""
import json
from pathlib import PurePosixPath, PureWindowsPath
import re
import sys

IDENTITY = (
    "task_ref", "owner_ref", "group_ref", "repository_root", "common_dir",
    "worktree_path", "branch", "base_commit", "execution_commit", "child_pins",
)
TERMINAL = {"success", "abort", "cancel", "failed", "handoff", "retired"}
REQUIRED_TRUE = (
    "owner_stopped", "no_live_consumers", "unlocked", "clean",
    "unique_evidence_safe", "children_closed", "checkpoint_reachable",
)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def path_identity(value):
    """Lexical guard only: native filesystem/Git identity remains authoritative."""
    if not nonblank(value) or "\x00" in value:
        return None
    windows = PureWindowsPath(value)
    if windows.is_absolute():
        if str(windows).startswith(("\\\\?\\", "\\\\.\\")) or ("/" in value and "\\" in value):
            return None
        parts = re.split(r"[/\\]", value)
        if any(part in {".", ".."} or part.endswith((".", " ")) for part in parts):
            return None
        return ("windows", str(windows).casefold())
    if PurePosixPath(value).is_absolute() and not value.startswith("//") and "\\" not in value:
        if any(part in {".", ".."} for part in value.split("/")):
            return None
        return ("posix", str(PurePosixPath(value)))
    return None


def decide(record, observed):
    """Return a next-step disposition, never a deletion command or authority."""
    def hold(reason):
        return {"action": "HOLD", "reason": reason, "branch": "PRESERVE"}

    if not isinstance(record, dict) or not isinstance(observed, dict):
        return hold("missing owner record or observations")
    identity = record.get("identity")
    actual = observed.get("identity")
    if not isinstance(identity, dict) or set(identity) != set(IDENTITY):
        return hold("incomplete lease identity")
    if any(not nonblank(identity[k])
           for k in IDENTITY if k not in ("branch", "child_pins")):
        return hold("incomplete lease identity")
    if identity["owner_ref"].strip().lower() in {"unknown", "unassigned"}:
        return hold("owner identity unknown")
    paths = [path_identity(identity[key]) for key in ("repository_root", "common_dir", "worktree_path")]
    if any(p is None for p in paths) or len({p[0] for p in paths}) != 1:
        return hold("missing or ambiguous native path identity")
    if paths[0] == paths[2]:
        return hold("ordinary repository root is not an owned linked worktree")
    def full_oid(value):
        return isinstance(value, str) and re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", value) is not None and any(c != "0" for c in value)
    if any(not full_oid(identity[key]) for key in ("base_commit", "execution_commit")):
        return hold("invalid commit identity")
    if identity["branch"] is not None and (
        not nonblank(identity["branch"])
    ):
        return hold("invalid branch identity")
    if not isinstance(identity["child_pins"], dict) or any(
        not nonblank(k) or not full_oid(v)
        for k, v in identity["child_pins"].items()
    ):
        return hold("invalid child pins")
    if actual != identity:
        return hold("lease identity mismatch")
    if record.get("cleanup_authorized") is not True:
        return hold("cleanup ownership unknown")
    outcome = record.get("outcome")
    if not isinstance(outcome, str) or outcome not in TERMINAL:
        return hold("active, recoverable or unknown task")
    intent = record.get("intent")
    if intent == "preserve":
        return {"action": "PRESERVE", "reason": "explicit owner retention", "branch": "PRESERVE"}
    if intent != "retire":
        return hold("retirement intent unknown")
    for field in REQUIRED_TRUE:
        if observed.get(field) is not True:
            return hold(field + " not independently established")
    if outcome == "success" and observed.get("integration_verified") is not True:
        return hold("integration not verified")
    if outcome == "handoff":
        if observed.get("handoff_accepted") is not True:
            return hold("handoff not accepted")
        kind = record.get("handoff_kind", "source")
        if kind not in ("source", "evidence_only"):
            return hold("handoff kind unknown")
        if kind == "source" and observed.get("remote_checkpoint_verified") is not True:
            return hold("source handoff remote delivery pending")
    registered = observed.get("registered")
    path_exists = observed.get("path_exists")
    if registered is False and path_exists is False:
        if observed.get("removal_readback") is not True:
            return hold("absence is not retirement evidence")
        # A retired declaration alone cannot turn an unmerged branch into a
        # deletion candidate. Only independently integrated success may qualify.
        branch = "PRESERVE"
        if (outcome == "success" and identity["branch"] is not None
                and record.get("branch_policy") == "delete_integrated"
                and observed.get("branch_unused") is True
                and observed.get("branch_target_reachable") is True):
            branch = "NORMAL_DELETE_ELIGIBLE"
        return {"action": "VERIFY_RETIRED", "reason": "exact absence and checkpoint readback",
                "branch": branch}
    if outcome == "retired" or registered is not True or path_exists is not True:
        return hold("registration/path inconsistent; reconcile without force")
    return {"action": "NORMAL_REMOVE_ELIGIBLE", "reason": "recheck native facts immediately before removal",
            "branch": "PRESERVE"}


def main():
    try:
        payload = json.load(sys.stdin)
        result = decide(payload["record"], payload["observed"])
    except (ValueError, TypeError, KeyError):
        result = {"action": "HOLD", "reason": "invalid input", "branch": "PRESERVE"}
    print(json.dumps(result, sort_keys=True))
    return 2 if result["action"] == "HOLD" else 0


if __name__ == "__main__":
    sys.exit(main())
