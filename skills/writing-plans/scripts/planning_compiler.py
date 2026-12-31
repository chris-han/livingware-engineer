"""Pure normalized planning compiler/verifier; no I/O, authority grant or scheduling.

MIT licensed. Host adapters qualify declarations and own all state and execution.
Pair with dependency_kernel.py from the same source revision.
"""
from collections import defaultdict
from copy import deepcopy

if __package__:
    from .dependency_kernel import DEPENDENCY_CONTRACT_VERSION, calculate, groups, ids
else:
    from dependency_kernel import DEPENDENCY_CONTRACT_VERSION, calculate, groups, ids

PLANNING_CONTRACT_VERSION = 1
_EVIDENCE_STATES = {"SATISFIED", "UNSATISFIED", "UNKNOWN", "STALE", "CONFLICT"}
_PACKAGE_FIELDS = ("source", "check", "produces", "requires", "acceptance",
                   "resources", "state", "priority", "consumed", "revision", "duration")


def _nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def _clause_set(value):
    return {frozenset(group) for group in value}


def compile_plan(spec):
    """Validate declared facts/contracts and compile dependency snapshot v1.

    INVALID has diagnostics, but no executable snapshot/projection. VALID means
    well-formed and structurally grounded, not completion or authorization.
    NOT_APPLICABLE is an explicit simple-work result, never a ready frontier.
    """
    diagnostics = []
    root_source = (spec.get("source") if isinstance(spec, dict) else None)
    if not _nonempty(root_source):
        root_source = "spec"

    def add(severity, code, subject, source, detail):
        diagnostics.append(dict(severity=severity, code=code, subject=subject,
                                source=source if _nonempty(source) else root_source,
                                detail=detail))

    def error(code, subject, source, detail):
        add("ERROR", code, subject, source, detail)

    def warn(code, subject, source, detail):
        add("WARNING", code, subject, source, detail)

    def result(status, snapshot=None, projection=None):
        diagnostics.sort(key=lambda d: (d["severity"], d["code"], d["subject"],
                                        d["source"], d["detail"]))
        return dict(contract_version=PLANNING_CONTRACT_VERSION,
                    dependency_contract_version=DEPENDENCY_CONTRACT_VERSION,
                    status=status, diagnostics=diagnostics, snapshot=snapshot,
                    projection=projection)

    def has_errors():
        return any(d["severity"] == "ERROR" for d in diagnostics)

    def map_field(obj, key, subject, source, *, required=True):
        val = obj.get(key, None if required else {})
        if (not isinstance(val, dict)
                or any(not _nonempty(k) or not isinstance(v, dict) for k, v in val.items())):
            error("INVALID_SCHEMA", subject, source, key + " must map IDs to objects")
            return {}
        return val

    def checked_ids(obj, key, subject, source, *, required=False):
        try:
            return ids(obj.get(key, None if required else []))
        except ValueError as exc:
            error("INVALID_SCHEMA", subject, source, key + ": " + str(exc))
            return []

    def checked_groups(obj, key, subject, source, *, required=False):
        try:
            value = groups(obj.get(key, None if required else []))
        except ValueError as exc:
            error("INVALID_SCHEMA", subject, source, key + ": " + str(exc))
            return []
        if len(_clause_set(value)) != len(value):
            warn("REDUNDANT_CLAUSE", subject, source, key + " contains a duplicate AND clause")
        return value

    def check_source(obj, subject):
        source = obj.get("source")
        if not _nonempty(source):
            error("MISSING_SOURCE", subject, root_source, "declaration requires a nonempty source reference")
        return source

    if not isinstance(spec, dict):
        error("INVALID_SCHEMA", "spec", root_source, "expected a normalized object")
        return result("INVALID")
    check_source(spec, "spec")
    if type(spec.get("contract_version")) is not int or spec["contract_version"] != PLANNING_CONTRACT_VERSION:
        error("UNSUPPORTED_CONTRACT_VERSION", "spec", root_source, "expected planning contract v1")
    if not _nonempty(spec.get("revision")):
        error("INVALID_SCHEMA", "spec", root_source, "revision must identify the exact normalized input")
    mode = spec.get("mode")
    if mode == "simple":
        if any(spec.get(key) for key in ("goal", "packages", "decompositions", "actions",
                                         "facts", "occupied", "properties", "owners", "environments")):
            error("MODE_CONFLICT", "spec", root_source, "simple mode cannot hide a declared dependency graph")
        return result("INVALID" if has_errors() else "NOT_APPLICABLE")
    if mode != "coupled":
        error("INVALID_SCHEMA", "spec", root_source, "mode must be simple or coupled")
    if has_errors():
        return result("INVALID")

    properties = map_field(spec, "properties", "spec", root_source)
    owners = map_field(spec, "owners", "spec", root_source)
    envs = map_field(spec, "environments", "spec", root_source)
    actions = map_field(spec, "actions", "spec", root_source)
    packages = map_field(spec, "packages", "spec", root_source)
    parents = map_field(spec, "decompositions", "spec", root_source, required=False)
    goal = checked_groups(spec, "goal", "spec", root_source, required=True)
    if not goal:
        error("EMPTY_GOAL", "spec", root_source, "coupled work requires selected outcome groups")

    def check_property(prop, subject, source):
        if prop not in properties:
            error("UNDECLARED_PROPERTY", subject, source, prop)

    for prop, item in sorted(properties.items()):
        source = check_source(item, prop)
        if item.get("kind") not in ("deliverable", "external") or not _nonempty(item.get("version")):
            error("INVALID_PROPERTY", prop, source, "kind and exact version required")
        if "alternatives" in item:
            checked_ids(item, "alternatives", prop, source, required=True)
    for group in goal:
        for prop in group:
            check_property(prop, "goal", root_source)

    owner_caps, owner_envs, env_caps, env_lanes = {}, {}, {}, {}
    for name, item in sorted(owners.items()):
        source = check_source(item, name)
        owner_caps[name] = set(checked_ids(item, "capabilities", name, source, required=True))
        owner_envs[name] = set(checked_ids(item, "environments", name, source, required=True))
        for env in sorted(owner_envs[name] - envs.keys()):
            error("UNKNOWN_ENVIRONMENT", name, source, env)
    for name, item in sorted(envs.items()):
        source = check_source(item, name)
        env_caps[name] = set(checked_ids(item, "capabilities", name, source, required=True))
        env_lanes[name] = set(checked_ids(item, "resources", name, source, required=True))
    all_lanes = set().union(*env_lanes.values())
    occupied = checked_ids(spec, "occupied", "spec", root_source)
    for lane in sorted(set(occupied) - all_lanes):
        error("UNDECLARED_RESOURCE", "occupied", root_source, lane)

    contracts = {}
    for name, item in sorted(actions.items()):
        source = check_source(item, name)
        cap = set(checked_ids(item, "capabilities", name, source, required=True))
        req = checked_groups(item, "requires", name, source)
        acc = checked_groups(item, "acceptance", name, source)
        prod = checked_ids(item, "produces", name, source, required=True)
        read = checked_ids(item, "reads", name, source)
        write = checked_ids(item, "writes", name, source)
        lanes = checked_ids(item, "resources", name, source)
        if not prod:
            error("EMPTY_DELIVERABLE", name, source, "action must declare outputs")
        for prop in prod + read + [v for g in req + acc for v in g]:
            check_property(prop, name, source)
        for prop in sorted(set(read) - {p for g in req for p in g}):
            error("UNDECLARED_READ_PREREQUISITE", name, source, prop)
        for lane in sorted(set(write) - set(lanes)):
            error("UNPROTECTED_WRITE", name, source, lane)
        for lane in sorted(set(lanes) - all_lanes):
            error("UNDECLARED_RESOURCE", name, source, lane)
        allowed_envs = None
        if "environments" in item:
            allowed_envs = set(checked_ids(item, "environments", name, source, required=True))
            if not allowed_envs:
                error("ACTION_NO_ENVIRONMENT", name, source, "explicit action environment set is empty")
            for allowed in sorted(allowed_envs - envs.keys()):
                error("UNKNOWN_ENVIRONMENT", name, source, allowed)
        contracts[name] = (cap, req, acc, prod, lanes, allowed_envs)

    compiled = {}
    producers = defaultdict(list)
    lane_users = defaultdict(list)
    running_users = defaultdict(list)
    for name, item in sorted(packages.items()):
        source = check_source(item, name)
        if name in parents:
            error("DECOMPOSITION_ID_COLLISION", name, source, "package and parent IDs must be distinct")
        if not _nonempty(item.get("check")):
            error("MISSING_CHECK", name, source, "independent observable check required")
        action, owner, env = (item.get(k) for k in ("action", "owner", "environment"))
        if not _nonempty(action) or action not in contracts:
            error("UNSUPPORTED_ACTION", name, source, repr(action))
        if not _nonempty(owner) or owner not in owners:
            error("UNKNOWN_OWNER", name, source, repr(owner))
        if not _nonempty(env) or env not in envs:
            error("UNKNOWN_ENVIRONMENT", name, source, repr(env))
        authority = item.get("authority")
        if (not isinstance(authority, dict) or type(authority.get("authorized")) is not bool
                or not _nonempty(authority.get("ref"))):
            error("MISSING_AUTHORITY", name, source, "explicit Boolean decision and source ref required")
            authorized = False
        else:
            authorized = authority["authorized"]
        if _nonempty(owner) and owner in owners and _nonempty(env) and env in envs:
            if env not in owner_envs[owner]:
                error("OWNER_ENVIRONMENT_MISMATCH", name, source, owner + " / " + env)
        req = checked_groups(item, "requires", name, source)
        acc = checked_groups(item, "acceptance", name, source)
        prod = checked_ids(item, "produces", name, source, required=True)
        lanes = checked_ids(item, "resources", name, source)
        consumed = checked_ids(item, "consumed", name, source)
        state, priority = item.get("state", "pending"), item.get("priority", 0)
        if state not in ("pending", "running", "done") or type(priority) is not int:
            error("INVALID_PACKAGE_STATE", name, source, "expected pending/running/done and integer priority")
        if not prod:
            error("EMPTY_DELIVERABLE", name, source, "package must declare outputs")
        for prop in prod + [p for g in req + acc for p in g]:
            check_property(prop, name, source)
        if _nonempty(action) and action in contracts:
            caps, need, proof, output, resources, allowed_envs = contracts[action]
            if _nonempty(env) and allowed_envs is not None and env not in allowed_envs:
                error("ACTION_ENVIRONMENT_MISMATCH", name, source, action + " / " + env)
            for key, actual, expected in (("requires", req, need), ("acceptance", acc, proof)):
                extra = _clause_set(actual) - _clause_set(expected)
                missing = _clause_set(expected) - _clause_set(actual)
                for group in sorted(sorted(g) for g in extra):
                    error("UNJUSTIFIED_DEPENDENCY", name, source, key + ": " + repr(group))
                for group in sorted(sorted(g) for g in missing):
                    error("MISSING_DEPENDENCY", name, source, key + ": " + repr(group))
            if set(prod) != set(output):
                error("OUTPUT_CONTRACT_MISMATCH", name, source, action)
            if set(lanes) != set(resources):
                error("RESOURCE_CONTRACT_MISMATCH", name, source, action)
            if _nonempty(owner) and owner in owners:
                for cap in sorted(caps - owner_caps[owner]):
                    error("OWNER_CAPABILITY_MISMATCH", name, source, cap)
            if _nonempty(env) and env in envs:
                for cap in sorted(caps - env_caps[env]):
                    error("ENVIRONMENT_CAPABILITY_MISMATCH", name, source, cap)
        if _nonempty(env) and env in envs:
            for lane in sorted(set(lanes) - env_lanes[env]):
                error("ENVIRONMENT_RESOURCE_MISMATCH", name, source, lane)
        for prop in prod:
            producers[prop].append(name)
        for lane in lanes:
            lane_users[lane].append(name)
            if state == "running":
                running_users[lane].append(name)
        if state == "running" and not authorized:
            error("RUNNING_WITHOUT_AUTHORITY", name, source, "running package has no declared authority")
        if len(prod) > 1:
            warn("REVIEW_PACKAGE_GRANULARITY", name, source, "multiple outputs; consider split only if independently useful")
        if "duration" in item:
            d = item["duration"]
            if (not isinstance(d, dict) or not _nonempty(item.get("revision"))
                    or d.get("revision") != item["revision"] or type(d.get("seconds")) is not int
                    or d["seconds"] < 0 or d.get("kind") not in ("estimated", "measured")
                    or not _nonempty(d.get("ref")) or (state == "running" and d.get("remaining") is not True)):
                warn("UNQUALIFIED_DURATION", name, source, "timing input is not qualified for a scalar estimate")
            elif d["kind"] == "estimated":
                warn("ESTIMATED_DURATION", name, source, d["ref"])
        # Copy only legacy snapshot fields; semantic declarations remain with caller.
        compiled[name] = {k: deepcopy(item[k]) for k in _PACKAGE_FIELDS if k in item}
        compiled[name]["authorized"] = authorized

    for prop, item in sorted(properties.items()):
        names = sorted(producers[prop])
        alt = item.get("alternatives", [])
        if (isinstance(alt, list) and all(_nonempty(a) for a in alt)
                and (len(names) > 1 or "alternatives" in item) and sorted(alt) != names):
            error("UNDECLARED_ALTERNATIVE_PRODUCERS", prop, item.get("source"), repr(names))
    for lane, names in sorted(lane_users.items()):
        if len(running_users[lane]) > 1:
            error("RESOURCE_CONFLICT", lane, root_source,
                  "exclusive resource has simultaneous declared occupancy: " + repr(sorted(running_users[lane])))
        elif len(names) > 1:
            warn("SHARED_RESOURCE", lane, root_source, repr(sorted(names)))

    facts = spec.get("facts", {})
    known_refs = set()
    if not isinstance(facts, dict) or any(not _nonempty(k) for k in facts):
        error("INVALID_SCHEMA", "facts", root_source, "expected property→evidence lists")
        facts = {}
    compiled_facts = {}
    for prop, records in sorted(facts.items()):
        check_property(prop, "facts", root_source)
        if not isinstance(records, list):
            error("INVALID_SCHEMA", prop, root_source, "expected evidence list")
            continue
        valid_records = []
        for record in records:
            if (not isinstance(record, dict) or not _nonempty(record.get("ref"))
                    or not isinstance(record.get("status"), str)
                    or record["status"] not in _EVIDENCE_STATES):
                error("INVALID_EVIDENCE", prop, root_source, "evidence needs exact ref and supported status")
                continue
            ref = record["ref"]
            if (record.get("property") != prop or prop not in properties
                    or record.get("version") != properties[prop].get("version")):
                error("EVIDENCE_VERSION_MISMATCH", prop, ref, "property or exact declared version differs")
                continue
            known_refs.add(ref)
            valid_records.append({k: deepcopy(record[k]) for k in ("property", "ref", "status")})
        compiled_facts[prop] = valid_records
    for name, item in sorted(compiled.items()):
        for ref in checked_ids(item, "consumed", name, item.get("source")):
            if ref not in known_refs:
                error("UNKNOWN_CONSUMED_EVIDENCE", name, item.get("source"), ref)

    # Parent hierarchy is explicit: no inference from task count or names.
    parent_children, parent_goals = {}, {}
    for name, item in sorted(parents.items()):
        source = check_source(item, name)
        children = checked_ids(item, "children", name, source, required=True)
        goals = checked_groups(item, "goal", name, source, required=True)
        if not children or not goals:
            error("EMPTY_DECOMPOSITION", name, source, "parent needs children and selected outcomes")
        for child in children:
            if child not in packages and child not in parents:
                error("UNKNOWN_DECOMPOSITION_CHILD", name, source, child)
        for prop in [p for g in goals for p in g]:
            check_property(prop, name, source)
        parent_children[name], parent_goals[name] = children, goals
    if has_errors():
        return result("INVALID")

    # Use existing kernel for readiness and groundedness. Only explicitly declared
    # external inputs may seed optimistic structural reachability.
    snapshot = dict(revision=spec["revision"], goal=deepcopy(goal), packages=compiled,
                    facts=compiled_facts, occupied=deepcopy(occupied))
    external = [p for p, item in sorted(properties.items()) if item["kind"] == "external"]
    projection = calculate(snapshot, external_inputs=external)
    for prop, status in sorted(projection["evidence_state"].items()):
        if status == "CONFLICT":
            error("EVIDENCE_CONFLICT", prop, properties[prop]["source"], "inconsistent declared exact evidence")
    support = set(projection["support"])
    unresolved, ungrounded = set(projection["unresolved"]), set(projection["ungrounded"])
    for prop in sorted(unresolved.intersection(external)):
        warn("EXTERNAL_INPUT_OPEN", prop, properties[prop]["source"], "declared external input not satisfied")
    failed_goal = False
    for group in goal:
        if set(group) <= ungrounded:
            failed_goal = True
            code = ("MISSING_SELECTED_PRODUCER" if set(group) <= unresolved else "UNREACHABLE_GOAL")
            error(code, "goal", root_source, repr(group))
    if ungrounded and not failed_goal:
        warn("UNREACHABLE_ALTERNATIVE", "goal", root_source, repr(sorted(ungrounded)))
    usable_refs = {ref for refs in projection["support"].values() for ref in refs}
    for name, item in sorted(compiled.items()):
        for ref in sorted(set(item.get("consumed", [])) - usable_refs):
            warn("RECHECK_CONSUMPTION", name, item["source"], ref)

    # Topological parent expansion; each declared parent goal must be represented
    # in its descendant contracts or independently qualified evidence.
    todo = set(parents)
    descendants = {}
    while todo:
        ready = sorted(name for name in todo
                       if all(child in packages or child in descendants
                              for child in parent_children[name]))
        if not ready:
            for name in sorted(todo):
                error("DECOMPOSITION_CYCLE", name, parents[name]["source"], repr(parent_children[name]))
            break
        for name in ready:
            children = set()
            for child in parent_children[name]:
                children.update({child} if child in packages else descendants[child])
            descendants[name] = children
            covered = support | {prop for child in children
                                 for prop in compiled[child]["produces"] if compiled[child]["authorized"]}
            for group in parent_goals[name]:
                if not set(group) & covered:
                    error("DECOMPOSITION_GOAL_UNCOVERED", name, parents[name]["source"], repr(group))
            todo.remove(name)

    return result("INVALID" if has_errors() else "VALID",
                  None if has_errors() else snapshot,
                  None if has_errors() else projection)



def form_plan(spec):
    """Normalize explicit action bindings, then derive work through the kernel.

    A binding describes an eligible or explicitly unauthorized owner/environment
    assignment; it is not a pre-existing package. The action contract supplies
    exact outputs, execution edges, acceptance obligations and resource lanes.
    The result is a proposal only, not plan activation or dispatch.
    """
    def reject(code, source, detail):
        return dict(contract_version=PLANNING_CONTRACT_VERSION,
                    dependency_contract_version=DEPENDENCY_CONTRACT_VERSION,
                    status="INVALID", proposal_only=True, proposal=None,
                    proposed_packages={}, snapshot=None, projection=None,
                    diagnostics=[dict(severity="ERROR", code=code, subject="formation",
                                      source=source if _nonempty(source) else "spec",
                                      detail=detail)])

    if not isinstance(spec, dict):
        return reject("INVALID_SCHEMA", None, "expected a normalized object")
    if spec.get("mode") == "simple":
        if spec.get("bindings"):
            return reject("MODE_CONFLICT", spec.get("source"), "simple mode cannot hide action bindings")
        return dict(compile_plan(spec), proposal_only=True, proposal=None, proposed_packages={})
    if "packages" in spec:
        return reject("MODE_CONFLICT", spec.get("source"), "formation accepts bindings, not already formed packages")
    bindings, actions = spec.get("bindings"), spec.get("actions")
    if (not isinstance(bindings, dict) or
            any(not _nonempty(k) or not isinstance(v, dict) for k, v in bindings.items())
            or not isinstance(actions, dict)):
        return reject("INVALID_SCHEMA", spec.get("source"), "expected binding and action ID maps")
    proposal = deepcopy(spec)
    proposal.pop("bindings")
    catalog = {}
    inherited = ("produces", "requires", "acceptance", "resources")
    for name, binding in sorted(bindings.items()):
        if any(key in binding for key in inherited) or any(key in binding for key in ("state", "consumed", "authorized")):
            return reject("FORMATION_BINDING_CONFLICT", binding.get("source"),
                          name + " must not override action edges, state or authority")
        action_id = binding.get("action")
        action = actions.get(action_id, {}) if _nonempty(action_id) else {}
        if not isinstance(action, dict):
            action = {}
        package = deepcopy(binding)
        for key in inherited:
            package[key] = deepcopy(action.get(key, []))
        catalog[name] = package
    proposal["packages"] = catalog
    compiled = compile_plan(proposal)
    selected = ((compiled["projection"] or {}).get("work", []) if compiled["status"] == "VALID" else [])
    return dict(compiled, proposal_only=True,
                proposal=proposal if compiled["status"] == "VALID" else None,
                proposed_packages={name: deepcopy(catalog[name]) for name in selected})
