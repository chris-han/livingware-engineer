#!/usr/bin/env python3
"""Compute the Livingware frontier and persist explicitly selected local plan state."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sqlite3
import sys

import dependency_store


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


def ids(values):
    if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
        raise ValueError("expected a list of nonempty property/resource IDs")
    if len(set(values)) != len(values):
        raise ValueError("duplicate ID in list")
    return values


def groups(value):
    if not isinstance(value, list):
        raise ValueError("expected AND-list of OR-groups")
    result = [ids(group) for group in value]
    if any(not group for group in result):
        raise ValueError("empty OR-group")
    return result


def calculate(snapshot):
    revision = snapshot["revision"]
    if not isinstance(revision, str) or not revision.strip():
        raise ValueError("revision must identify this input snapshot")
    goal = groups(snapshot["goal"])
    packages = snapshot["packages"]
    facts = snapshot.get("facts", {})
    occupied = set(ids(snapshot.get("occupied", [])))
    producers = defaultdict(list)
    definitions = {}
    for name, p in packages.items():
        if not name.strip() or not p["source"].strip() or not p["check"].strip():
            raise ValueError("each package requires identity, source and independent check")
        produces = ids(p["produces"])
        if not produces:
            raise ValueError(f"package {name} has no deliverable")
        requires = groups(p.get("requires", []))
        acceptance = groups(p.get("acceptance", []))
        resources = ids(p.get("resources", []))
        status = p.get("state", "pending")
        priority = p.get("priority", 0)
        if status not in ("pending", "running", "done") or type(priority) is not int:
            raise ValueError(f"invalid package state or priority: {name}")
        if type(p.get("authorized", False)) is not bool:
            raise ValueError(f"authorized must be Boolean: {name}")
        if status == "running":
            occupied.update(resources)
        definitions[name] = (requires, acceptance, resources, produces)
        for prop in produces:
            producers[prop].append(name)

    support = {}
    statuses = {}
    for prop, records in facts.items():
        positives, negatives = set(), set()
        problems = set()
        if not isinstance(records, list):
            raise ValueError("facts must be lists of evidence records")
        for record in records:
            status, ref = record["status"], record["ref"]
            if status not in ("SATISFIED", "UNSATISFIED", "UNKNOWN", "STALE", "CONFLICT"):
                raise ValueError(f"invalid evidence status: {prop}")
            if not isinstance(ref, str) or not ref.strip():
                raise ValueError(f"evidence reference required: {prop}")
            if record["property"] != prop:
                problems.add("UNKNOWN")
            elif status == "SATISFIED":
                positives.add(ref)
            elif status == "UNSATISFIED":
                negatives.add(ref)
            else:
                problems.add(status)
        if "CONFLICT" in problems or (positives and negatives):
            statuses[prop] = "CONFLICT"
        elif positives:
            statuses[prop] = "SATISFIED"
            support[prop] = sorted(positives)
        elif negatives:
            statuses[prop] = "UNSATISFIED"
        elif "STALE" in problems:
            statuses[prop] = "STALE"
        else:
            statuses[prop] = "UNKNOWN"

    def missing(requirements, available):
        return [group for group in requirements if not any(prop in available for prop in group)]

    def describe(requirements):
        return [{prop: statuses.get(prop, "UNKNOWN") for prop in group}
                for group in missing(requirements, support)]

    needed, seen = set(), set()
    unresolved = set()
    stack = [prop for group in missing(goal, support) for prop in group]
    # Expand only unsatisfied clauses; retain possible alternatives without claiming them.
    while stack:
        prop = stack.pop()
        if prop in seen:
            continue
        seen.add(prop)
        eligible = [n for n in sorted(producers[prop]) if packages[n].get("authorized", False)]
        if not eligible:
            unresolved.add(prop)
        for name in eligible:
            if name in needed:
                continue
            needed.add(name)
            req, acc, _, _ = definitions[name]
            stack.extend(p for group in missing(req + acc, support) for p in group)

    # Optimistic least fixed point: seed externally unresolved inputs, never seed
    # a producer's effects merely because its task is done. Any remainder has
    # no grounded derivation within this catalog, even under that assumption.
    possible = set(support) | unresolved
    changed = True
    while changed:
        prev_size = len(possible)
        for name in needed:
            req, acc, _, prod = definitions[name]
            if not missing(req + acc, possible):
                possible.update(prod)
        changed = prev_size != len(possible)
    ungrounded = sorted(seen - possible)

    ready, waiting, blocked, accepted = [], [], {}, []
    for name in sorted(needed | set(packages)):
        p = packages[name]
        req, acc, resources, prod = definitions[name]
        state = p.get("state", "pending")
        if state == "done" and all(prop in support for prop in prod) and not missing(req + acc, support):
            accepted.append(name)
            continue
        if name not in needed:
            continue
        reasons = {
            "requires": describe(req), "acceptance_requires": describe(acc),
            "occupied": sorted(set(resources) & occupied),
        }
        if state in ("running", "done"):
            waiting.append(name)
            reasons["state"] = ("running" if state == "running" else "requalify_before_repeat")
        elif not reasons["requires"] and not reasons["occupied"]:
            ready.append(name)
            continue
        blocked[name] = {key: val for key, val in reasons.items() if val}
    ready.sort(key=lambda name: (-packages[name].get("priority", 0), name))
    return {
        "revision": revision, "work": sorted(needed), "ready": ready,
        "next": ready[0] if ready else None, "waiting": waiting, "blocked": blocked,
        "accepted": accepted, "missing_goal": describe(goal), "unresolved": sorted(unresolved),
        "ungrounded": ungrounded, "support": support, "evidence_state": statuses,
        "candidates": {prop: [{"package": n, "source": packages[n]["source"]}
                              for n in sorted(producers[prop]) if n in needed]
                       for prop in sorted(seen)},
    }


def critical_path(snapshot):
    """Optional dependency-only lower bound; never a dispatch or resource schedule."""
    frontier = calculate(snapshot)
    packages = snapshot["packages"]
    support = frontier["support"]
    dependencies, unresolved, open_acceptance = {}, [], []
    queue = []

    def resolve(group, consumer, kind):
        if any(prop in support for prop in group):
            return None
        candidates = sorted({item["package"] for prop in group
                             for item in frontier["candidates"].get(prop, [])})
        # Do not select an alternative just because it is the only local producer:
        # an unresolved external property may be the actually intended route.
        if len(group) != 1 or len(candidates) != 1:
            unresolved.append(dict(consumer=consumer, kind=kind,
                                   properties=group, candidates=candidates))
            return None
        name = candidates[0]
        if name not in dependencies:
            dependencies[name] = set()
            queue.append(name)
        return name

    for group in groups(snapshot["goal"]):
        resolve(group, None, "goal")
    while queue:
        name = queue.pop()
        p = packages[name]
        for group in groups(p.get("requires", [])):
            producer = resolve(group, name, "requires")
            if producer is not None:
                dependencies[name].add(producer)
        for group in groups(p.get("acceptance", [])):
            if not any(prop in support for prop in group):
                open_acceptance.append(dict(consumer=name, properties=group))
                # Proof is a necessary obligation, not an execution predecessor.
                resolve(group, name, "acceptance")

    durations, unknown, lanes = {}, [], defaultdict(list)
    occupied = set(snapshot.get("occupied", []))
    for name, p in packages.items():
        if p.get("state", "pending") == "running":
            occupied.update(p.get("resources", []))
    for name in sorted(dependencies):
        p = packages[name]
        d = p.get("duration")
        valid = (isinstance(d, dict) and isinstance(p.get("revision"), str)
                 and bool(p["revision"].strip()) and d.get("revision") == p["revision"]
                 and type(d.get("seconds")) is int and d["seconds"] >= 0
                 and d.get("kind") in ("measured", "estimated")
                 and isinstance(d.get("ref"), str) and bool(d["ref"].strip())
                 and p.get("state", "pending") != "done"
                 and (p.get("state", "pending") != "running" or d.get("remaining") is True))
        if valid:
            durations[name] = d["seconds"]
        else:
            unknown.append(name)
        for lane in p.get("resources", []):
            lanes[lane].append(name)

    # Longest path in the selected execution DAG, ignoring resource serialization.
    # Kahn traversal avoids recursion on long plans; unresolved proof cycles are
    # also surfaced by the existing groundedness projection.
    successors = defaultdict(list)
    degree = {name: len(pred) for name, pred in dependencies.items()}
    for name, preds in dependencies.items():
        for pred in preds:
            successors[pred].append(name)
    roots = sorted(name for name, count in degree.items() if not count)
    order = []
    while roots:
        name = roots.pop()
        order.append(name)
        for succ in sorted(successors[name]):
            degree[succ] -= 1
            if not degree[succ]:
                roots.append(succ)
    cyclic = sorted(set(dependencies) - set(order))
    completion, paths = {}, {}
    if not unresolved and not unknown and not cyclic and not frontier["ungrounded"]:
        for name in order:
            preds = dependencies[name]
            pred = max(preds, key=lambda n: (completion[n], n)) if preds else None
            completion[name] = (completion[pred] if pred is not None else 0) + durations[name]
            paths[name] = (paths[pred] if pred is not None else []) + [name]
    status = ("SATISFIED" if not frontier["missing_goal"] else
              "CONDITIONAL" if unresolved else
              "UNKNOWN" if unknown or cyclic or frontier["ungrounded"] else "PROJECTED")
    end = max(completion, key=lambda n: (completion[n], n)) if completion else None
    seconds = (0 if status == "SATISFIED" else completion[end]
               if status == "PROJECTED" and end is not None else None)
    pending_lanes = {lane: [name for name in names if packages[name].get("state", "pending") == "pending"]
                     for lane, names in sorted(lanes.items()) if lane in occupied}
    return dict(revision=frontier["revision"], status=status,
                dependency_lower_bound_seconds=seconds,
                critical_path=paths[end] if end is not None else [],
                unresolved_routes=unresolved, unknown_durations=unknown,
                cycle_or_downstream=cyclic, ungrounded=frontier["ungrounded"],
                open_acceptance=open_acceptance,
                duration_basis={name: {key: packages[name]["duration"][key]
                                       for key in ("seconds", "kind", "ref", "revision")}
                                for name in sorted(durations)},
                resource_conflicts={lane: names for lane, names in sorted(lanes.items()) if len(names) > 1},
                occupied_lanes=sorted(occupied),
                occupied_conflicts={lane: names for lane, names in pending_lanes.items() if names},
                resource_constrained_schedule=False, ready=frontier["ready"],
                missing_goal=frontier["missing_goal"])


def impact(before, after):
    old, new = calculate(before), calculate(after)
    changed = {prop for prop in old["evidence_state"].keys() | new["evidence_state"].keys()
               if (old["evidence_state"].get(prop), old["support"].get(prop))
               != (new["evidence_state"].get(prop), new["support"].get(prop))}
    witnesses = {ref for prop in changed for ref in old["support"].get(prop, [])}
    names = before["packages"].keys() | after["packages"].keys()
    revisions = {name: (before["packages"].get(name, {}), after["packages"].get(name, {}))
                 for name in names}
    # Index property consumers once. Structural changes must seed traversal
    # even when no evidence value changed in this revision.
    consumers = defaultdict(set)
    affected = set()
    pending = list(changed)
    for name, (prev, curr) in revisions.items():
        for package in (prev, curr):
            for group in package.get("requires", []) + package.get("acceptance", []):
                for prop in group:
                    consumers[prop].add(name)
        if prev != curr or witnesses.intersection(prev.get("consumed", [])):
            affected.add(name)
            pending.extend(prev.get("produces", []) + curr.get("produces", []))
    checked = set()
    while pending:
        prop = pending.pop()
        if prop in checked:
            continue
        checked.add(prop)
        for name in consumers[prop] - affected:
            affected.add(name)
            prev, curr = revisions[name]
            pending.extend(prev.get("produces", []) + curr.get("produces", []))
    for name in names:
        if (old["blocked"].get(name) != new["blocked"].get(name)
                or (name in old["ready"]) != (name in new["ready"])
                or (name in old["accepted"]) != (name in new["accepted"])):
            affected.add(name)
    return {"previous_revision": old["revision"], "revision": new["revision"],
            "changed_properties": sorted(changed), "potentially_affected": sorted(affected),
            "recheck_consumption": sorted(name for name, p in before["packages"].items()
                                           if witnesses.intersection(p.get("consumed", []))),
            "newly_ready": sorted(set(new["ready"]) - set(old["ready"])),
            "preserved_acceptance": sorted((set(old["accepted"]) & set(new["accepted"])) - affected),
            "missing_goal": new["missing_goal"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["derive", "validate", "ready", "next", "impact", "explain", "resume",
                                              "init", "snapshot", "transition", "replace", "critical-path"])
    parser.add_argument("plan")
    parser.add_argument("--before")
    parser.add_argument("--package")
    parser.add_argument("--from", dest="source")
    parser.add_argument("--expect-revision")
    parser.add_argument("--change")
    args = parser.parse_args()
    try:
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
        if args.operation == "critical-path":
            print(json.dumps(critical_path(snapshot), sort_keys=True))
            return
        if args.operation == "snapshot":
            calculate(snapshot)
            print(json.dumps(snapshot, sort_keys=True))
            return
        if args.operation == "impact":
            if not args.before:
                raise ValueError("impact needs --before")
            result = impact(load(args.before), snapshot)
        else:
            result = calculate(snapshot)
            if args.operation == "resume" and storage_path(args.plan) is not None:
                result["reconcile_before_retry"] = sorted(name for name, package in snapshot["packages"].items()
                                                         if package.get("state") == "running")
            if args.operation == "next":
                result = {key: result[key] for key in ("revision", "next", "ready")}
            elif args.operation == "explain" and args.package:
                if args.package not in snapshot["packages"]:
                    raise ValueError(f"unknown package: {args.package}")
                result = {"revision": result["revision"], "package": args.package,
                          "ready": args.package in result["ready"],
                          "accepted": args.package in result["accepted"],
                          "reasons": result["blocked"].get(args.package, {}),
                          "missing_goal": result["missing_goal"]}
        print(json.dumps(result, sort_keys=True))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, sqlite3.Error) as error:
        parser.exit(2, f"invalid plan: {error}\n")


if __name__ == "__main__":
    main()
