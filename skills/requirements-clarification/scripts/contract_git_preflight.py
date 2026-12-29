#!/usr/bin/env python3
"""Read-only Git identity preflight for declared requirement/contract paths.

Exit 0: no identity divergence requiring reconciliation; 1: affected baseline
needs review; 2: invalid or unavailable input. No exit code proves semantics,
acceptance, or permission to merge.
"""
import argparse
import json
import subprocess
import sys
from pathlib import PurePosixPath


def git(repo, *args, allowed=(0,)):
    p = subprocess.run(
        ["git", "-C", repo, "--literal-pathspecs", *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if p.returncode not in allowed:
        raise ValueError(p.stderr.decode(errors="replace").strip() or f"git {args[0]} failed")
    return p


def resolve(repo, ref):
    return git(repo, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}").stdout.decode().strip()


def validate_path(path):
    p = PurePosixPath(path)
    if not path or p.is_absolute() or ".." in p.parts or str(p) != path or "\\" in path or any(ord(x) < 32 for x in path):
        raise ValueError(f"not an exact repository-relative path: {path!r}")


def entry(repo, revision, path):
    raw = git(repo, "ls-tree", "-z", revision, "--", path).stdout
    if not raw:
        return None
    if raw.count(b"\0") != 1:
        raise ValueError(f"path is not one exact entry: {path}")
    meta, name = raw[:-1].split(b"\t", 1)
    mode, kind, oid = meta.decode("ascii").split()
    if name.decode("utf-8") != path or kind != "blob" or mode not in ("100644", "100755"):
        raise ValueError(f"not a regular tracked file: {path}")
    return {"mode": mode, "oid": oid}


def classify(b, c, t):
    if b == c == t:
        return "UNCHANGED"
    if c == t:
        return "CONVERGED"
    if t == b:
        return "CANDIDATE_ONLY"
    if c == b:
        return "TARGET_CHANGED_CONSUMED_SOURCE"
    return "CONCURRENT_DELTA"


def inspect(repo, base, candidate, target, paths):
    base, candidate, target = (resolve(repo, x) for x in (base, candidate, target))
    ancestry = {
        key: git(repo, "merge-base", "--is-ancestor", base, rev, allowed=(0, 1)).returncode == 0
        for key, rev in (("candidate", candidate), ("target", target))
    }
    results = []
    for path in dict.fromkeys(paths):
        validate_path(path)
        b, c, t = (entry(repo, rev, path) for rev in (base, candidate, target))
        if b is None and c is None and t is None:
            raise ValueError(f"path absent from all three revisions: {path}")
        results.append({"path": path, "base": b, "candidate": c, "target": t, "state": classify(b, c, t)})
    needs_review = not all(ancestry.values()) or any(
        x["state"] in ("TARGET_CHANGED_CONSUMED_SOURCE", "CONCURRENT_DELTA") for x in results
    )
    return {
        "base": base, "candidate": candidate, "target": target, "base_is_ancestor": ancestry,
        "paths": results, "identity_review_required": needs_review,
        "semantic_acceptance": "NOT_EVALUATED",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".")
    parser.add_argument("--base", required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--path", action="append", required=True, help="exact tracked contract/requirement path, repeat for dependencies")
    args = parser.parse_args()
    try:
        result = inspect(args.repo, args.base, args.candidate, args.target, args.path)
    except (ValueError, OSError) as exc:
        print(json.dumps({"error": str(exc), "semantic_acceptance": "NOT_EVALUATED"}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if result["identity_review_required"] else 0


if __name__ == "__main__":
    sys.exit(main())
