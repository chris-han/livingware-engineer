#!/usr/bin/env python3
"""Compute the Livingware frontier and persist explicitly selected local plan state."""
import argparse
import json
from pathlib import Path
import re
import sqlite3
import sys

import dependency_store
from dependency_kernel import calculate, critical_path, groups, ids, impact, project_operation


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


SQLITE_MARKER = "<!-- livingware-dependencies: sqlite -->"
DEPENDENCY_BLOCK = r"^```livingware-dependencies[ \t]*\n(.*?)^```[ \t]*$"


def storage_path(path):
    path = Path(path)
    if path.suffix.lower() == ".sqlite3":
        return path
    if path.suffix.lower() == ".md":
        text = path.read_text(encoding="utf-8-sig")
        if SQLITE_MARKER in text.splitlines():
            if re.search(DEPENDENCY_BLOCK, text, re.M | re.S):
                raise ValueError("SQLite plan must not also contain an inline dependency graph")
            return path.with_suffix(".deps.sqlite3")
    return None


PROSE_PLAN = object()


def load(path, *, allow_prose=False):
    db = storage_path(path)
    if db is not None:
        return dependency_store.snapshot(db)
    content = Path(path).read_text(encoding="utf-8-sig")
    if Path(path).suffix.lower() == ".md":
        blocks = re.findall(DEPENDENCY_BLOCK, content, re.M | re.S)
        if (allow_prose and content.strip() and not blocks
                and not re.search(r"^\s*(?:```+|~~~+|<!--)\s*livingware-depend", content, re.I | re.M)):
            return PROSE_PLAN
        if len(blocks) != 1:
            raise ValueError("expected exactly one livingware-dependencies block")
        content = blocks[0]
    return json.loads(content, object_pairs_hook=unique_object)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["derive", "validate", "ready", "next", "impact", "explain", "resume",
                                              "init", "snapshot", "transition", "replace", "critical-path",
                                              "form", "compile"])
    parser.add_argument("plan")
    parser.add_argument("--before")
    parser.add_argument("--package")
    parser.add_argument("--from", dest="source")
    parser.add_argument("--expect-revision")
    parser.add_argument("--change")
    args = parser.parse_args()
    try:
        if args.operation in {"form", "compile"}:
            from planning_compiler import compile_plan, form_plan
            if any(x is not None for x in (args.before, args.package, args.source,
                                           args.expect_revision, args.change)):
                raise ValueError("formation/compilation accepts normalized JSON only")
            if args.plan == "-":
                content = sys.stdin.read()
            elif Path(args.plan).suffix.lower() == ".json":
                content = Path(args.plan).read_text(encoding="utf-8-sig")
            else:
                raise ValueError("formation/compilation requires a JSON file or stdin")
            declared = json.loads(content, object_pairs_hook=unique_object)
            result = form_plan(declared) if args.operation == "form" else compile_plan(declared)
            print(json.dumps(result, sort_keys=True))
            if result["status"] == "INVALID":
                parser.exit(2)
            return
        if args.operation in {"init", "transition", "replace"}:
            db = storage_path(args.plan)
            if db is None:
                raise ValueError("mutation requires a .sqlite3 target or a marked SQLite plan")
            if args.operation == "init":
                if not args.source:
                    raise ValueError("init requires --from with an explicit graph source")
                seed = load(args.source)
                dependency_store.init(db, seed, calculate)
                result = calculate(seed)
            else:
                if not args.expect_revision:
                    raise ValueError("mutation requires --expect-revision")
                if args.operation == "replace":
                    if not args.source:
                        raise ValueError("replace requires --from with an explicit graph source")
                    result = dependency_store.replace(db, args.expect_revision, load(args.source), calculate)
                else:
                    if not args.package or not args.change:
                        raise ValueError("transition requires --package and --change JSON file")
                    change = json.loads(Path(args.change).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
                    result = dependency_store.transition(db, args.expect_revision, args.package, change, calculate)
            print(json.dumps(result, sort_keys=True))
            return
        allow_prose = args.operation in {"validate", "ready", "critical-path"} and args.package is None
        snapshot = load(args.plan, allow_prose=allow_prose)
        if snapshot is PROSE_PLAN:
            print(json.dumps({"status": "NOT_APPLICABLE", "reason": "No dependency graph declared. "
                              "Follow the written plan and check authority separately."}))
            return
        before = load(args.before) if args.operation == "impact" and args.before else None
        result = project_operation(snapshot, args.operation, before=before, package=args.package,
                                   reconcile_running=(args.operation == "resume"
                                                      and storage_path(args.plan) is not None))
        print(json.dumps(result, sort_keys=True))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, sqlite3.Error) as error:
        parser.exit(2, f"invalid plan: {error}\n")


if __name__ == "__main__":
    main()
