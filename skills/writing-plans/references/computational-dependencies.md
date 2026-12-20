# Computational dependency operator

Use when local blockers, alternative evidence, or recovery actually affect a multi-package plan. For a simple linear plan, follow the written steps without adding a graph. Unscoped `validate` and `ready` on Markdown without a declaration report `NOT_APPLICABLE`. This conveys no plan validation, readiness or authority. Malformed declarations still fail. Resolve the Python 3 script from the installed skill root (`writing-plans/scripts/dependency_operator.py`); on Windows use the configured Python 3 interpreter. No install of extra dependencies. Run the script against the existing plan reference. Its output is a disposable projection, not a parallel ledger.

The shape below is shared by a standalone JSON seed, SQLite custody and an existing Markdown-backed plan. Leave existing Markdown-backed plans unchanged unless the owner explicitly migrates them. `revision` identifies these exact inputs. Use subject/property/scope/revision in each property ID (or another unambiguous exact identity); no wildcard or newest-version binding. Use arrays of OR groups joined by AND. `requires` blocks execution, `acceptance` blocks proof but not otherwise useful execution, `resources` lists exclusive local lanes, and higher numeric `priority` wins among ready packages. Merely preferred order is not an edge. `occupied` is the current known lane occupancy, not a lock. An explicit `authorized: true` reflects existing authority, it does not confer it. Each catalog package has `source`, `check`, `produces`, optional `requires`, `acceptance`, `resources`, `priority`, `state` (pending/running/done) and `consumed` (exact actual evidence refs for impact). Confirm semantic discovery and eligibility against real sources before recording them.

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

Dependency formation follows [Function First and test-scoped qualification](../../../docs/mvl-laws.md#function-first-governance-by-necessity-integration-by-contract). Use `requires` only for indispensable execution properties, `acceptance` for necessary proof conditions, and goal predicates only for binding final acceptance. Separate optional assurance from the required goal. Current authorized fixtures may establish generic functional properties without historical account or session dependencies; exact historical claims retain their original scope. The operator computes declared semantics, not the necessity of an edge; the accountable lead must reconcile unjustified edges before declaring a goal blocked.

## Durable task status in local SQLite

For a new WSL plan needing restart-safe task transitions, keep intent, acceptance and human decisions in the plan Markdown. Add the exact standalone line `<!-- livingware-dependencies: sqlite -->` instead of an inline block. The sibling `PLAN.deps.sqlite3` is the only live owner of that plan's graph, tasks and evidence references. Keep it on local Linux storage, not in Git, on a shared mount or in a synchronized directory. Move/retain it with the plan when relocating or backing up the execution. This is not a network, cross-device or filesystem-loss recovery service.

- Start with a grounded JSON seed (or read an existing plan without modifying it): `dependency_operator.py init PLAN.md --from SEED.json`. If explicitly migrating a Markdown plan, initialize its sibling database by passing that database's name and the existing plan as `--from`; confirm equal `ready` results, then replace the inline block with the marker before further state changes. A marked plan with no readable database fails closed. Never update both.
- Read with `ready PLAN.md` and `resume PLAN.md`. Commit `pending → running` before executing, then `running → done` together with qualified evidence after verification. Use `transition PLAN.md --package ID --expect-revision REV --change CHANGE.json`. The change has `state` and optionally `consumed` (exact refs) and `facts` (complete evidence lists for changed properties). A stale revision is refused: reload, reconcile, and only then retry. Successful writes return the new revision and computed frontier.
- On resume, `reconcile_before_retry` lists interrupted running tasks. Check actual outputs or owner receipts; record verified completion without replay. If there was no effect and retry is safe, set `state: "pending", reconciled: true` before starting over. Uncertain effects stay running; a restart alone does not authorize repeating them.
- For a material replan, use `snapshot PLAN.md` as a temporary prior revision and `replace PLAN.md --expect-revision REV --from REVISED.json`. Compare affected work with `impact PLAN.md --before PRIOR.json`; discard temporary JSON once it is no longer needed. Keep recorded state of started packages; model newly required evidence as a successor or independent obligation rather than resetting history.
- Core CLI can read the marked plan through its existing dependency projection commands; only the Livingware operator writes the database. Keep one accountable Codex executor. Parallelize safe tools and jobs, not agents. At terminal integrated verification, report the whole plan once with package outcomes and scope limits.
