# Portable normalized planning compiler — contract v1

This small pure compiler is the shared planning-formation and verification boundary.
It consumes finite, already normalized, source-bound declarations. It is not a
natural-language planner, optimization scheduler, model service, authorization
service or plan store. Host owners discover actual contracts and qualify their
facts. Neither a candidate nor a passing report grants authority to execute.

## Optional Livingware entry

Use only when materially coupled work warrants formation/verification and the
knowledge needed for it is available, not for ordinary simple edits. Both
commands are read-only:

```text
python3 <skill-root>/writing-plans/scripts/dependency_operator.py form normalized.json
python3 <skill-root>/writing-plans/scripts/dependency_operator.py compile normalized.json
```

Use `-` in place of the filename for JSON on stdin. Invalid declarations return
exit code 2 with a structured INVALID result, except malformed JSON/arguments
which fail with an explanatory error. No plan file, SQLite store, task state or
external system is modified by either command. Review the proposed packages and
source references with the incumbent accountable owner; adopt only accepted
changes into the existing authoritative plan, then use its current dependency
operator. Do not introduce a second graph, checklist or mandatory approval step.

## Contract

Example with finite declarations, source-bound split and an exact two-lane
join: [synthetic V227 regression fixture](../../../tests/writing-plans/planning_compiler_v227_v1.json).
This fixture is a normalized structural replay of the Windows/Linux acceptance
decomposition issue, not original application acceptance or measured latency.

Input is a JSON object:

| Field | Meaning |
| --- | --- |
| `contract_version` | Integer 1. Distinct from dependency snapshot contract v1. |
| `revision`, `source` | Nonempty exact input identity and authoritative source reference. |
| `mode` | `simple` for explicitly graph-free work; `coupled` for a declared graph. A simple request has no graph/bindings and returns NOT_APPLICABLE, not readiness. |
| `goal` | Selected exact property IDs, existing AND-list of OR-groups. |
| `properties` | Map exact property IDs to `{source, version, kind}`; kind is `deliverable` or `external`. IDs must be scoped/version-bound by the caller; opaque IDs are not rewritten. When multiple packages produce the same property, explicitly list their IDs in `alternatives`. Separate different outcomes or evidence versions rather than aliasing them. |
| `owners` | Map owner IDs to `{source, capabilities:[id], environments:[id]}` from actual eligible facts. |
| `environments` | Map environment IDs to `{source, capabilities:[id], resources:[exclusive lane id]}`. |
| `actions` | Map action contract IDs to `{source, capabilities:[id], produces:[property id], requires:AND/OR, acceptance:AND/OR, reads:[property id], writes:[exclusive lane id], resources:[lane id]}`. Optional `environments:[id]` explicitly bounds the sites where an action contract is eligible; an eligible owner at another site does not make the action movable. Omitted list fields other than capabilities/produces mean empty. Reads are declared execution dependencies; writes require their exclusive resource lane. |
| `bindings` (form only) | Map prospective package IDs to `{source,check,action,owner,environment,authority:{authorized:boolean,ref}}`. Each binding is a sourced assignment, not an already formed package. Optional priority/revision/duration retain legacy semantics. It cannot override action outputs, dependency/acceptance edges, resource lanes, or provide running/done state. |
| `packages` (compile only) | Same as bindings with declared `produces,requires,acceptance,resources` matching the action contract and optional existing `state,priority,consumed,revision,duration`. Requires and acceptance are distinct; normalize equivalent clause order only. A supplied extra edge or missing clause is an error, not silently repaired. |
| `facts` | Map exact IDs to arrays of `{property,version,ref,status}`: versions must equal the corresponding property declaration, status is SATISFIED, UNSATISFIED, UNKNOWN, STALE or CONFLICT. Existing exact evidence must have actual support; missing external inputs remain explicitly open. |
| `occupied` | Current exclusive-lane occupancy, separate from dependencies. |
| `decompositions` | Optional map parent IDs to `{source,goal,children:[package or parent ID]}` for supplied decomposition; declared children must cover each selected parent outcome or qualified evidence. Shared children are possible; parent cycles and uncovered parent goals are errors. |

A `form` call constructs the exact package catalog from finite action contracts
and supplied owner/environment/authority bindings, preserving action edges and
separating scope-local independently verifiable work. The existing dependency
kernel derives the needed work and ready frontier. The result's
`proposed_packages` contains that selected work, not all available recipes;
`proposal` retains the full catalog and declared metadata for review. This is
real bounded formation, not synthesis of unseen actions or allocation of an
unknown owner. When no eligible producer exists for a selected property,
the report preserves that defect. Explicit alternatives remain alternatives.

`compile` validates an already declared package catalog and emits the existing
dependency snapshot v1; it delegates projection to the same kernel.
The additive kernel parameter `external_inputs` restricts optimistic structural
reachability to expressly declared external inputs. Without that parameter,
previous v1 projection and operator behavior are unchanged. The kernel's
existing ready/blocked/acceptance/impact semantics remain authoritative.

Both return `contract_version`, `dependency_contract_version`, `status`,
`diagnostics` (stable codes and `severity,subject,source,detail`),
`snapshot` and `projection`. VALID means structurally grounded, not necessarily
ready, accepted or complete. INVALID has no snapshot/projection; NOT_APPLICABLE
also has no graph/projection. `form` additionally marks `proposal_only: true`
and includes `proposal` and `proposed_packages` (empty/null on refusal).

Examples of hard defects: unsupported action, missing/unknown owner or
environment, capability/owner-environment/action-site mismatch, missing sourced
authority declaration, undeclared property or unjustified edge, missing edge or
output/resource contract mismatch, unprotected declared write, undeclared
alternative producers, missing selected producer, unreachable selected goal,
actual simultaneous running lane conflict, mismatched evidence/version, conflicting
evidence, missing consumed evidence reference or invalid parent decomposition.
Diagnostics identify the exact declaration and reference supplied. A known
external input that is not satisfied, a shared lane with pending work, a viable
OR route with an unreachable alternative, possible coarse grouping, duplicate
logical clause, estimated duration or a consumption needing recheck remains a
warning/optimization input or blocking fact at the relevant kernel boundary;
it does not create a blanket procedural gate. Preferred order is priority, not
an invented dependency. A declared action contract itself may be wrong; this
compiler does not infer its necessity or detect all missing real-world facts.

## Cross-host reuse

The portable modules `skills/writing-plans/scripts/planning_compiler.py` and
`dependency_kernel.py` are MIT licensed. Carry these two files from the same
accepted immutable Git commit (and retain LICENSE); pin their exact source hashes
and contract versions in the existing Semantier adapter. Both direct script-path and package-relative imports are supported without editing the source.
Import `compile_plan`
and `form_plan` through that supported local adapter to use the same pure
functions, not via a network call or installation of Livingware inside the
Runtime. The adapter qualifies owner, capability, exact evidence, scope and
authority through its own existing owners, supplies normalized JSON and retains
the report in its existing plan lifecycle. Never use a compiler result to grant
authority, execute, mutate another owner's state, or translate UNKNOWN into
SATISFIED. An installed Livingware agent may use the bundled read-only CLI for
the same contract; do not calculate an unchanged projection twice.

Single-owner action bindings, finite typed dependencies and exclusive lanes are
supported. Indivisible team concurrency, travel/movable devices, calendar/time
windows, task allocation/scheduling, duration optimization, budget optimum,
unseen natural-language intent and semantic evidence qualification are not
proved by this module. Project only a source-supported structural subset when
using benchmarks with those requirements, and report unsupported full cases
separately. Do not represent a structural pass as a benchmark scheduling score.
