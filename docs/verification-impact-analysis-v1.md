# Verification Impact Analysis v1

Status: Active engineering verification policy

Verification Impact Analysis (VIA) selects the smallest verification surface capable of falsifying the claim implied by a change. It exists to reduce CI time, agent latency, and token cost without weakening evidence.

At architecture selection, apply [Development and Verification Economy](architecture-delta-principle.md#development-and-verification-economy): prefer common sufficient mechanisms and compatible local/serving evidence rather than independent environment-specific test lanes. Actual host, configuration, dependency and trust-boundary differences still require the affected checks; shared code or identical names do not prove equivalence. Plan only the incremental checks needed to close those differences, not duplicate full campaigns.

Apply [Verification-First Refactoring](architecture-delta-principle.md#verification-first-refactoring) before implementing an authorized material change: assess the affected acceptance contract as well as the production impact radius. Retain invariant checks, adapt superseded expectations, retire obsolete mechanism-specific tests/fixtures/smoke/UAT/CI/release gates, and add only missing required coverage. Update affected verification contracts first, including operator prerequisites enforcing old assumptions. Preserve valid oracles, actual trust boundaries and required integrated acceptance; neither old gate failure nor a desire for green authorizes a contract change. Reuse existing plan and test owners; no new matrix or test lane.

## Principle

Test scope follows observed production impact radius, not diff size and not habit. Scope does not determine execution frequency: an R3 change needs goal-level E2E evidence, not an E2E run after every task.

```text
changed production surface
  -> relationship-aware impact analysis
  -> affected seams, consumers, trust boundaries, and user paths
  -> smallest sufficient verification
  -> broader verification only when blast radius or uncertainty requires it
```

Prefer a current code graph when it materially improves confidence. `codebase-memory-mcp` can supply `search_graph`, `trace_path`, `query_graph`, `search_code`, and `get_code_snippet`. Whole-repository indexing is not a prerequisite for a bounded change; when graph evidence is unavailable, use targeted static/source evidence and state the lower confidence.

Apply [test-scoped authorization and history-independent qualification](mvl-laws.md#function-first-governance-by-necessity-integration-by-contract): use current eligible test scope and reproducible inputs for ordinary functional verification. Verify governance and required integrated properties separately; original historical identity and evidence are prerequisites only for claims that actually require them. Preserve actual authorization and do not substitute fixture evidence for a stronger claim.

## Claim boundary and acceptance closure

For each materially changed requirement, specification, decision basis or delivery claim, establish **complete boundary definition + falsifiable acceptance criteria** before implementation or reliance. Start from the authorized claim and an observable acceptance predicate; trace backward through the actual dependency graph to all material transitive dependencies that can change the result or its validity: input facts and evidence versions, assumptions and constraints, computation and transformation owners, source/build dependencies, configuration, authority, execution environment and the final consumed artifact. Follow effective runtime/build wiring rather than merely direct imports or declared component names. Record known gaps and explicit exclusions with reasons; unknown material dependencies remain unverified. Completeness is relative to the declared claim and justified scope, not an exhaustive inventory of the world or every file.

Bind each material dependency to its existing owner and relevant version/state, map each required predicate to an observable or discriminating test in the existing spec/plan and runner, and choose the smallest sufficient positive and, where a false pass is plausible, negative control. If a source, assumption, boundary, transform, config or requirement materially changes, propagate impact along its dependency relations; revisit only invalidated claims and coverage. Validate the resulting decision or delivered property after the last transformation that can alter it. Shared names, locally correct components, a green checklist or an earlier proof on a different dependency closure cannot establish the integrated claim.

Maintain bidirectional traceability from intended outcome to requirements, allocated functions/interfaces, realization/configuration, verification and intended-use validation; follow both predecessor and proposed dependency bases, including removed relations. A trace link alone is not current applicability, conformance or a passing result. In material system models distinguish the meaning and direction of derived-from (with rationale), allocation of responsibility, design satisfaction claim, verification activity, execution result and evidential support or contradiction. Keep existing native schema/notation; do not conflate a planned test, a modeled satisfaction link, or an implemented mitigation with an observed and applicable result. For materially coupled work, distinguish claim scopes in the existing plan: agreed contract; independently verified component(s); verified actual composition of compatible versions; and validated intended use on the required delivery target. Match verification method to the claim (inspection, analysis/proof, executable test or actual demonstration); make skipped/inapplicable/unverified cases explicit and never count them as passing. A provider/consumer compatibility result must identify the supported contract, effective candidate versions and any affected deployed versions; bind release order to the real compatibility/dependency relation, not branch order or a global shipping date. No mandatory compatibility service or new lifecycle-state system. For decision analysis, capture feasible alternatives, admissibility and evaluation criteria, evidence and counter-evidence, assumptions, material uncertainty and sensitivity: prioritize resolving uncertainty that can change the alternative ranking, conclusion or lawful next action. Verify input/model/analysis and validate intended-use fitness independently of selection/authorization; do not silently infer no impact from an incomplete graph.

Use the existing requirement/spec traceability, computational dependencies, executable acceptance and candidate metadata; no second graph or mandatory ledger. A bounded change can reference an already established closure and unaffected evidence. Extend an existing acceptance predicate only when required coverage is missing or its basis changes.

## Radius classes

- `R0` — local behavior only: focused TDD/unit-level behavior evidence.
- `R1` — one production seam: focused integration across the affected seam.
- `R2` — multi-component production path: real-component integration through the affected path.
- `R3` — user journey, UI, cross-process, or multiple architectural boundaries: vertical/E2E evidence; real-browser verification for affected UI behavior.

Broad suites are justified when impact is itself broad or uncertain: shared-core changes, schema migrations, auth/security boundaries, dependency upgrades, release candidates, highly reused abstractions, or unresolved fan-out.

## Stratified verification cadence

- `D0 — deterministic invariants`: cheap mechanical checks on relevant mutations.
- `D1 — local semantic sentinels`: focused behavior, contract and necessary real-component integration checks during implementation.
- `D2 — full semantic audits`: broad or expensive suites at the integrated goal/release candidate, explicit periodic triggers, or demonstrated broad risk. A task completion, commit or phase transition alone is not a trigger.

## Goal-level E2E, task-level focused verification

This section owns the shared scheduling and evidence-economy contract. Planning, execution and completion skills reference it rather than starting separate campaigns.

**Real E2E is a goal-completion gate, not a per-task completion gate.** For new or materially changed user-facing journeys, the earlier [interactive mock UX acceptance](ia-before-ui.md#ux-first-interactive-acceptance) is a distinct product-design decision before new backend functionality, not an early real E2E campaign or qualification of an internal contract. Finish all implementation tasks in the current goal's task list with focused checks; assemble the candidate, ready its real services/dependencies and fixtures, then run one consolidated E2E campaign before declaring the goal achieved. Final acceptance and cleanup tasks naturally follow implementation readiness; do not require them to finish before the campaign that proves them.

For a UI goal, start from the actual application UI and drive the connected user journey through CDP or the project's qualified UI automation adapter. Verify relevant backend effects and persistence, not only visible labels. API tests, mocked UI and screenshots alone cannot replace that journey. Use the required native/browser application; a web page cannot substitute for required native Electron acceptance. Non-UI goals use their real entry point; do not introduce a browser just for ceremony. When an affected defect or intended journey depends on consecutive operations or interruption/recovery, exercise the discriminating sequence on the actual required scope (for example successive turns, stop/restart, reopen or bounded recovery), assert the observed state/effect and affected safety invariants, and retain the relevant regression. Separate isolated component passes or high test counts cannot prove the connected sequence. Reuse equivalent existing evidence; repeat only enough to discriminate that failure and its affected paths, not a universal repeated-run quota.

One campaign may contain several scenarios, application targets and required ordering constraints. A Windows-first constraint orders final acceptance inside the campaign; it does not by itself defer Workspace implementation or require repeated Windows E2E during development. Honor explicit user/repository exceptions. Do not broaden scope to all platforms or all repository tests.

Earlier UI work is limited to a bounded diagnostic smoke when a named unresolved UI/native risk cannot be resolved more cheaply, or when explicitly required. Record only the reason and result in the existing tracker. A diagnostic smoke is not full E2E, is not required at every milestone, and does not unlock an otherwise unmet goal. Keep necessary local security, authorization, transaction and dependency tests early.

On failure, diagnose, repair and rerun the failed scenarios plus paths invalidated by the repair. Do not restart the whole campaign by default, retry until green, weaken assertions or erase failed attempts. Broaden reruns only for demonstrated shared-state/fan-out risk. Integration or merge invalidates evidence only when relevant contents, wiring, configuration, dependencies, fixtures, environment or acceptance contract changed; a new commit hash alone is not a full-rerun requirement. Final claims must cover the actual integrated candidate.

In delegated implementation, local evidence belongs to the work package's actual source/configuration and acceptance scope; the lead consumes it and verifies the assembled candidate at the integration boundary. A child return, custody transfer or reviewer change alone does not invalidate evidence. Independent assurance remains mandatory where required by the underlying risk or contract. Coalesce compatible changes before expensive shared builds/acceptance; isolated local checks may proceed concurrently when their state and authority permit.

## Marginal assurance across delivery stages

A test run must add engineering assurance: demonstrate a previously unverified required property, resolve a failure or material uncertainty, or re-establish evidence invalidated by a relevant change. Do not rerun a passing check merely because a task, agent, commit, review, merge, build, promotion or release phase changed. Before scheduling checks, consume existing applicable results and identify the remaining assurance gap. Consider actual claim-bearing source, dependencies, configuration, wiring, fixtures, environment and acceptance contract; neither hash equality alone nor a different commit alone determines reuse. A changed input warrants only the checks whose conclusions it can invalidate. Required independent review, security/authority controls and real target-specific acceptance remain binding.

**Verification Ordering Economy.** Place each required check in the earliest reliable evidence window: after the relevant inputs/transformations are available, before the first expensive, consequential or irreversible downstream action whose success the property can invalidate. When a known defect or materially changed seam is reproducible on source, a renderer, or an existing focused real-component fixture, resolve it there before packaging, signing or deployment. Use the smallest discriminating interaction/observable; do not advance a known failing candidate merely to obtain an installed witness. An early check neither substitutes for properties introduced by later transformations nor authorizes a full pre-build E2E suite. Reuse compatible prior checks, keep actual final-artifact and native/target acceptance for the remaining assurance gaps, and stop on sufficient evidence. Optimize failure detection latency and expected downstream rework, not the count of early gates. No universal gate matrix, repeated tests at every stage or assumed time-saving claim.

For any delivered artifact, verify the required property after the last transformation capable of invalidating it (for example final assembly, bundling, serialization, relocation or rendering), at the earliest useful point before costly or irreversible downstream actions. Intermediate verification is reusable but cannot establish a property lost by a later transformation. Reuse the existing executable regression or deterministic operator; inspect the actual final candidate rather than rebuild a representative substitute when the final bytes are available. Build once and promote the same eligible artifact by verified identity/hash; a separate target-specific acceptance or publisher change does not by itself require rebuilding or re-signing. Preserve the applicable signature, authority, configuration and actual integrated acceptance boundaries.

For ordinary containerized releases with a suitable local integration environment, develop and run focused unit/regression checks locally; complete remaining applicable integration, E2E/UAT and essential-boundary qualification on the integration-ready local release artifacts using the maintained equivalent deployment topology. Build once and promote the same qualified artifacts; verify their content identities and relevant configuration at the target. Remote serving acceptance is a bounded real integration smoke campaign covering health, actual authenticated/user entrypoints where required, deployment wiring and target-specific dependencies or trust-boundary differences not proven locally. Do not repeat the local suite on the serving host. A genuine environment-specific gap, native platform requirement, binding policy or changed input warrants the smallest additional check; do not claim equivalence without evidence. When a portable defect is found remotely, repair locally, requalify affected properties, promote only changed artifacts and repeat only the affected smoke. A successful local qualification is not proof of deployment, and health alone is not integration smoke.

Keep smoke, UAT, regression, CI and release predicates aligned with this allocation through Verification-First Refactoring. Remove redundant gate executions and stale prerequisites rather than creating a second verification service or mandatory evidence matrix. Reuse normal runner/CI/operator metadata; ordinary passing checks need no additional retained logs. Optimize total cost per verified outcome, not number of test runs. This is not a waiver of necessary coverage or permission to drop a failed check.

## Impact-driven asynchronous continuous integration

**Verify locally by default; integrate asynchronously when material impact warrants it; confirm the complete outcome before delivery.** Radius selects verification scope, not automatic frequency. Classify the actual changed behavior and transitive consumers at a meaningful candidate boundary (or when impact changes), using the existing VIA analysis. A bug fix is not inherently low-radius; neither a commit, file count, plan transition, nor a green unit test is itself an integration trigger.

| Impact | Default scheduling |
| --- | --- |
| R0: isolated local behavior | Focused local verification only; no shared integration job. |
| R1: one production seam | Focused seam verification; normally local. Use an existing asynchronous runner only when that real seam genuinely needs it. |
| R2: multi-component path | Queue the smallest affected real-component integration when relevant evidence is missing or invalidated and the candidate is ready. |
| R3: cross-process/user journey/architectural boundary | Queue affected vertical integration; coalesce required E2E at the integration-ready goal/release candidate under the existing campaign rule. |

Shared contracts, schema/migration, authentication/authority, provider or dependency pins, service topology, environment configuration and highly reused code can warrant R2/R3 even for a one-line fix. Unknown fan-out calls for a targeted dependency check, not automatic full-suite execution. An early integration smoke is justified only by a named material risk not cheaply resolvable locally; do not make full-stack readiness a prerequisite for ordinary coding or focused tests.

When an existing CI, build/test runner, or documented operator supports asynchronous execution, submit the selected work with its exact immutable source/dependency/configuration binding and required environment/fixture identity. Let the deterministic runner execute; continue authorized dependency-independent work instead of repeatedly polling or spending reasoning effort on waiting. If asynchronous execution is unavailable or unsuitable, use the existing synchronous path; never invent a background capability, new orchestration service, parallel implementation authorization, or mandatory queue. Do not proceed as though an unresolved required result passed.

- Coalesce compatible pending changes into one ready candidate and deduplicate equivalent test jobs; do not drop a required contract or negative control. Supersede obsolete queued candidates only when safe, retaining relevant failures, receipts and consequential-operation state.
- Serialize mutation of a shared integration environment under its existing single owner. Read-only inspection and independent local work may continue. A test job is not permission to deploy to production, take over an active executor, issue credit, or dispatch consequential requests.
- Consume completed results only for their actual candidate and affected seams. Reuse them on subsequent compatible candidates when the claim-bearing source, dependency, wiring, configuration, fixtures, environment and authority still apply. A hash change alone is not invalidation; a materially changed dependency invalidates the affected evidence. Component passes from incompatible environments do not establish integrated correctness.
- On failure distinguish product regression, missing/incorrect environment or bootstrap configuration, shared-resource ownership conflict, and genuinely unavailable authority/access. Repair through the existing owner; missing authorized setup is engineering work. If the same blocker recurs without new evidence or a changed prerequisite, stop repeating the unchanged probe and revise the recovery path or record the exact external blocker. Rerun only failed and invalidated paths.
- At final acceptance consume valid asynchronous results before scheduling additional tests. Required pending/failed evidence remains open; independent work may proceed, but neither queue submission nor partial integration qualifies the goal.

For multi-component delivery, preserve one reproducible maintained integration target via existing bootstrap/configuration owners where the selected outcome requires it. Resolve the material dependency chain early enough to avoid discovering missing service/account/configuration prerequisites one by one at final acceptance. Reuse ordinary local development and disposable focused fixtures where sufficient. Do not construct a new deployment, full environment inventory, approval checkpoint or report merely to classify a local fix. Record the minimal candidate/radius/result binding in the existing tracker or runner metadata, not a parallel ledger.

### Qualify foundational external dependencies first

For a material requirement that relies on a foundational dependency whose actual behavior is outside the team's implementation control (existing or new API, interface, service, platform or integration prerequisite), put independent qualification on the earliest dependency-ready work frontier. Run it in parallel with authorized internal work as soon as the relevant test inputs are available, without waiting for in-house components, packaging, signing, a completed UI or a full integration environment. Reuse applicable evidence; do not re-probe unchanged dependencies solely because a phase has changed.

At the actual dependency boundary, establish the effective configuration, endpoint/version, identity and scope, permissions, network and egress, and smallest real operation the relying claim needs. Use the existing authorized read-only or disposable test path and the smallest sufficient positive observation and, where a false pass is plausible, discriminating negative control. A check does not authorize external writes or spend; never expose credentials or protected data. Connectivity or credential admission alone does not prove an unexecuted operation; leave the required effect unverified if it cannot be safely tested. Record the actual scoped outcome and evidence in the existing plan or runner; distinguish verified, failed and UNKNOWN, including unavailable access or inputs. A failed or unproven dependency holds only its dependent claims and actions; proceed with independent work. Treat stubs and simulated integrations as insufficient evidence that the actual external dependency works; valid isolated qualification remains reusable but does not replace the required final assembled real E2E or target-specific acceptance.

## Development before container integration

**Native-first, container-late.** For containerized production targets, use the repository's maintained local source/dev server (native host or WSL where supported) for implementation, trial-and-error debugging, functional tests, connectivity checks and real-component integration wherever it can prove the affected behavior. Prefer incremental compilation, hot reload and existing dependency services over repeated application image builds. Qualify remaining container-specific properties on the integration-ready local Docker release candidate before promoting the same artifacts to the target. Inspect and reuse the pinned dependencies and test runner; repair missing dev packages there once. A missing SDK or test package is not a reason to inspect images, build a test container or move ordinary development into Docker. Reuse retained dependency services such as PostgreSQL; preserve shared services and unrelated state.

Freeze an integration-ready candidate with implementation complete and affected focused checks passing before inspecting, building or starting application containers for the final integration campaign. This is a readiness boundary, not a new approval checkpoint. Earlier container work requires an explicit user/repository requirement or a concrete container-specific uncertainty that cannot be resolved in the dev environment; keep that diagnostic bounded. Existing containerized dependencies may remain in use, and explicitly required native acceptance keeps its target and ordering.

After a final integration failure, repair ordinary functional defects in the dev environment. Rebuild affected images only when their contents or wiring changed, then rerun failed and invalidated acceptance paths under the shared campaign policy above. A phase transition alone does not justify a new build or campaign.

## Incremental evidence and stopping

Start from the current checkpoint, changed surfaces and existing executable assertions/results. Reuse supported coverage; inspect only changed, failed, missing or uncertain coverage. Read the original acceptance source when first establishing coverage, when it changes or when the checkpoint is insufficient—not at every phase. At final closure confirm no required condition remains failed or unverified; incrementality never permits silently dropping a requirement.

One run may prove many acceptance conditions. Reuse the observed outcome and use assertion IDs only where needed to resolve gaps. Ordinary passing tests require no separate retained logs, receipts, reports or screenshots; committed executable tests and necessary fixtures are the durable asset. Use [Token-Efficient Execution](../skills/using-superpowers/references/token-efficient-execution.md#2-keep-tool-output-bounded-and-falsifiable) for quiet output and evidence-retention exceptions. Do not create one evidence file per requirement, copy a requirement-to-evidence matrix at each stage, or generate a second ledger. Keep a minimal recovery checkpoint only when needed: relevant candidate/environment identity, available result reference, remaining gaps and next action. Available runner/CI/Git metadata can supply identities; do not invent a separate hash manifest by default. Reuse classifications such as `EXACT_REUSE`, `PARTIAL_REUSE` and `STALE` belong only where a changed contract or uncertain provenance makes the distinction useful.

When the required current-candidate evidence is sufficient, stop testing and reporting. Preserve product-required audit, financial, security and replay evidence and useful failure diagnostics under their existing retention owner; token economy is not permission to delete them or bypass acceptance.

## Token-bounded UI execution

Batch deterministic actions and assertions in a script; the LLM plans the journey and investigates exceptions rather than reasoning through every click. Reuse a controlled CDP connection within its ownership and identity boundaries; never share authentication/storage across accounts merely to reduce setup cost.

Bind the existing UI probe to the actual accessible/semantic target and state; prefer stable component slots, roles with unambiguous names or existing test identities over locale-dependent text, incidental DOM position or guessed menu locators. When investigating state-dependent styling, verify the real interaction, semantic state and computed presentation together (including pointer exit while an open menu persists where relevant). Confirm a material selector/fixture assumption cheaply before repeated automation. Do not add instrumentation or test IDs when existing stable selectors suffice. Read targeted DOM/accessible state and selected response fields. Avoid repeated full DOM, accessibility-tree, console or network dumps. Capture screenshots for failures or required visual assertions/key checkpoints, not after every action. Keep redacted logs/traces only when required or needed to diagnose an unresolved failure; do not feed them all back into model context.

Before a campaign, choose finite action, timeout, retry and output limits appropriate to the existing runner. Default tool-result budget: a one-line scoped PASS summary on ordinary success (up to 20 lines only for material integration findings); on failure, actionable assertions and at most 80 relevant diagnostic lines, with deeper inspection on demand. These are output defaults, not truncation of required evidence or requested complete reports. Expand only the excerpt needed to resolve the current failure. Do not introduce a telemetry service or a mandatory budget approval step.

Return the scoped verdict, missing/failed conditions, reusable result reference and next action. Record actual token/tool-call metrics when already available; otherwise say `UNKNOWN`. Text size, script automation and source checks do not prove realized token savings or improved agent behavior.

## Required evidence

For material changes, record enough in the existing plan/tracker or runner metadata to identify changed surfaces, relevant consumers/boundaries, uncertainty, R0–R3 radius, selected focused tests, and any required final journey. Do not fill a large template when a short delta and existing test references answer those questions. Broader omitted suites need a reason only when their omission is material to the claim.

## Relationship to MVL evaluation

VIA is not the product evaluation loop and R0–R3 are not MVL levels. VIA chooses implementation verification evidence. MVL evaluation measures whether the feature produced the intended value and learning. A feature can be locally verified yet fail its MVL outcome; an MVL experiment must not weaken real-component evidence. Preserve explicitly required human-benefit measurements; browser success does not establish reduced human cognitive load.

## Relationship to IA-before-UI

`docs/ia-before-ui.md` asks whether a user-facing structure is conceptually correct before production UI coding begins. VIA asks how broadly the resulting code must be verified and when that evidence is needed:

```text
IA-before-UI -> interactive UI + mock UX acceptance (when applicable)
            -> real integration tasks + focused checks
            -> integrated candidate ready
            -> one consolidated real-UI E2E campaign
            -> evidence-backed goal completion and authorized cleanup
```

No additional approval is implied by VIA. The applicable UX-first decision is separate from real E2E; reuse accepted unchanged UX and do not repeat the final campaign merely because that earlier design evidence exists.
