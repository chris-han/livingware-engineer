# Computational dependency operator

Use when local blockers, alternative evidence, or recovery actually affect a multi-package plan. Simple work needs no block. Resolve the Python 3 script from the installed skill root (`writing-plans/scripts/dependency_operator.py`); on Windows use the configured Python 3 interpreter. No install of extra dependencies. Run the script against the **existing authoritative plan**, not a parallel ledger. Output is disposable JSON.

Place one `livingware-dependencies` fenced JSON block in the plan. `revision` identifies these exact inputs. Use subject/property/scope/revision in each property ID (or another unambiguous exact identity); no wildcard or newest-version binding. Use arrays of OR groups joined by AND. `requires` blocks execution, `acceptance` blocks proof but not otherwise useful execution, `resources` lists exclusive local lanes, and higher numeric `priority` wins among ready packages. Merely preferred order is not an edge. `occupied` is the current known lane occupancy, not a lock. An explicit `authorized: true` reflects existing authority, it does not confer it. Each catalog package has `source`, `check`, `produces`, optional `requires`, `acceptance`, `resources`, `priority`, `state` (pending/running/done) and `consumed` (exact actual evidence refs for impact). Confirm semantic discovery and eligibility against real sources before recording them.

```livingware-dependencies
{
  "revision": "r1",
  "goal": [["release/ui@r1"], ["release/report@r1"]],
  "packages": {
    "ui": {"source": "UI contract §1", "check": "inspect UI", "authorized": true,
           "produces": ["release/ui@r1"]},
    "report": {"source": "report contract §2", "check": "reopen report", "authorized": true,
               "requires": [["release/doc@r1"], ["release/pack-a@r1", "release/pack-b@r1"]],
               "produces": ["release/report@r1"]}
  },
  "facts": {}
}
```

Each `facts` key maps to evidence objects with `property` (actual exact identity), `ref` and `status`: SATISFIED, UNSATISFIED, UNKNOWN, STALE or CONFLICT. For example `{"property":"release/doc@r1","ref":"qualified-doc-receipt@18","status":"SATISFIED"}` under `release/doc@r1`. The owner qualifies evidence and withdraws superseded support in the current snapshot, preserving historical evidence. The script never inspects external refs, turns expected effects or task completion into facts, or authorizes action. Before consuming a changed input, recheck any flagged exact consumption at its owner.

- `derive PLAN`: backward-expand missing goal predicates over authorized producers. `validate PLAN`: reject malformed data, surface `unresolved` (no authorized producer) and `ungrounded` (no solution even assuming external unknowns become available; check closed cycles). A path with an acyclic alternative can succeed. No solver for open-world intent.
- `ready PLAN`, `next PLAN`, `explain PLAN [--package ID]`: compute eligibility from current evidence, authority and occupied resources; a missing acceptance condition is still reported in the snapshot, not an execution barrier. Keep running or completed work out of the ready queue; do not repeat it implicitly. A `done` package without sufficient evidence is a requalification decision, not permission to replay side effects.
- `impact PLAN --before PRIOR_PLAN`: compare to a previous revision of the same authoritative plan. Inspect changed properties, potential downstream effects, invalid or changed exact references consumed and preserved acceptance. A potential impact does not invalidate alternate evidence by itself.
Prefer independently verifiable end-to-end work packages where practical; split by actual dependency or acceptance boundary, not by layer or executor count. Use the computed ready frontier rather than reconstructing the whole plan in each execution context. Share exact owner, property, evidence and affected dependency references; reopen only materially affected work. Preserve the existing single accountable executor and actual authority. A ready package is eligible, not necessarily worth concurrent execution; account for shared resources, integration and coordination costs.

- `resume PLAN`: reconstruct from the current snapshot after native host resume. Continue ready authorized work; read back partial effects before deciding what to repeat. Do not confuse an empty queue with verified completion, or indiscriminately reopen unrelated work.
