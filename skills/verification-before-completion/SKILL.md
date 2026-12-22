---
name: verification-before-completion
description: Use at an imminent final goal, integration, merge or release claim, or at delivery of an artifact when acceptance evidence needs checking. Do not preload during implementation or invoke for routine progress.
---

# Verification Before Completion

**Reuse → verify the delta → stop.** This is a claim check, not a second test campaign or evidence-production workflow.

1. Name the claim and read the latest checkpoint plus relevant change. Reuse existing assertions/results when their relevant source, configuration, dependencies, fixtures, environment and acceptance contract still apply. For a retained signed/built artifact, distinguish its exact source and bytes from later compatible changes to other components; reuse it unless its own delivered bytes, validity, compatibility or binding acceptance requirement is invalidated. A backend fix may require a new real end-to-end check without requiring a client rebuild. Inspect only missing, failed, changed or uncertain coverage; read original requirements when coverage is absent, ambiguous or changed.
2. Apply [Verification Impact Analysis](../../docs/verification-impact-analysis-v1.md#goal-level-e2e-task-level-focused-verification). Tasks use focused tests. Required UI E2E runs once as a consolidated campaign after all implementation tasks are integration-ready, before goal completion; consume that result here. Consume valid candidate-bound asynchronous integration results under VIA's [scheduling contract](../../docs/verification-impact-analysis-v1.md#impact-driven-asynchronous-continuous-integration); do not restart a satisfied campaign for a skill transition or unchanged merge. A queued or pending required result is not acceptance evidence, and passes from incompatible environments cannot be combined into an integrated claim. Rerun only failed or invalidated paths unless wider impact is demonstrated.
3. The lead checks actual assembled outcomes and valid child evidence, not merely green commands or agent claims. A required connected UI journey starts in the real UI and proves effects through real internal components. Check the intended continuous user outcome across affected component boundaries and material state transitions against the accepted requirements; individually passing subsystem journeys do not establish that combined outcome. Extend an existing journey only for uncovered or invalidated predicates. Keep unverified conditions visible; never infer PASS from mocks, labels or screenshots alone. If an accepted behavioral-spec delta is in scope, check only the changed claims against applicable existing evidence and confirm the authoritative owner reflects the authorized final behavior. Fill a genuine evidence gap with the smallest affected check; do not require a separate spec audit, traceability matrix, report, or E2E solely for spec synchronization.

For materially affected AI-context behavior, apply [Minimum Sufficient Context](../using-superpowers/SKILL.md#context-cost-discipline): verify the effective payload and retained access, task semantics, evidence and continuity together. Protect a qualified efficiency baseline with focused automated regressions; distinguish estimated overhead from provider-reported usage and total task cost. Repeat bounded matched model tests only for a material unresolved impact or required empirical claim, not every release.

For ordinary tests, use [Token-Efficient Execution](../using-superpowers/references/token-efficient-execution.md#2-keep-tool-output-bounded-and-falsifiable): observe actual passing execution, retain test code and necessary fixtures, and report only the scoped result and material gaps. No separate successful-run artifact or evidence report is required; reuse native runner metadata when applicable. Required execution-specific records remain binding.

Inherit qualified backend abstraction evidence when changed callers preserve the relevant SQL/schema, transaction, connection and persistence contracts. Revalidate only affected or previously unqualified properties; distinguish inherited backend qualification from newly observed CLI behavior. Do not require a fresh live backend fixture solely because a backend-neutral caller changed. Never infer backend parity from a different backend's test.

## Deliverable acceptance — all production work

**Local correctness ≠ integrated correctness ≠ user acceptance.** Use the intended user, job, deliverable and usage context from the authoritative requirements. At final acceptance, consider three distinct evidence layers:

- **Unit verification:** individual elements meet applicable correctness and domain constraints.
- **Integration verification:** assembled elements work together; check peer groups, shared contracts, cross-element consistency and whole-artifact coherence.
- **User acceptance testing (UAT):** exercise or inspect the actual integrated deliverable in its intended use, against the user's goal and observable acceptance criteria. Use a bounded reviewer-perspective acceptance pass for static artifacts when actual user participation is not required. Record it as agent-performed UAT, not human acceptance or measured benefit.

A local correction must preserve global consistency: verify the repaired element, affected peer group, containing composition and impacted deliverable relationships. Select only the smallest relevant checks, reuse valid evidence, and avoid repeating an existing E2E or domain review under a new label. These are evidence layers, not three mandatory separate test campaigns. Use domain skills for concrete criteria and the [deliverable acceptance examples](references/detailed-playbook.md#deliverable-acceptance-across-production-work) when needed. Do not invent user approval gates, reports or tests unrelated to the claim. Required actual human acceptance remains unverified until observed.

For a new or materially changed user-facing journey, confirm the recorded [early UX decision](../../docs/ia-before-ui.md#ux-first-interactive-acceptance) and later real integration evidence as distinct claims. The runnable mock preview and explicit owner acceptance establish the interaction direction only; do not count them as real business execution, permission, persisted state or full product acceptance. Do not repeat an applicable prior UX decision unless the journey materially changes.

## Plan completion gate

Confirm required conditions from existing results and gaps, not a newly rebuilt matrix or one file per requirement. Apply [Plan integration and retirement](../finishing-a-development-branch/references/plan-integration-and-retirement.md), including merged-result verification, authorized remote reachability, and worktree removal and execution-branch retirement where required. Plan disposition and outer-goal completion remain distinct; a negative outcome does not establish the goal.

Report only the scoped verdict, gaps and existing result reference. Sufficient evidence ends verification; failures return to repair, not an endless audit. Preserve required financial/security/replay records and explicit user requirements. Stop for human input only under the User Intervention Necessity Test.

Load [the detailed playbook](references/detailed-playbook.md) only for a specific unresolved validity, acceptance, artifact-review or closure question. No eager graph discovery, full-history reread, duplicate reports or raw CDP log dumps. Human usability and token savings remain unmeasured without actual measurements.
