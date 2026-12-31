# Architecture Delta Principle

**Status:** normative policy / invariant  
**Version:** 1.3  
**Date:** 2026-12-13

## Purpose

Architecture work begins by proving what must change, not by assuming that a new design is required. In an existing system, a proposed architecture change is admissible only when current evidence establishes a bounded difference between the required architectural properties and the observed architecture.

```text
Observed architecture + required properties
  -> semantic comparison
  -> verified architecture delta
  -> minimal candidate change
  -> verification evidence
```

This policy prevents architecture-by-assumption, duplicate capabilities, technology-driven rewrites, stale-state refactors, and attractive changes outside the actual requirement.

## Core invariant

Let `A_observed` be the architecture reconstructed from current admissible evidence and `A_required` the minimum architectural properties required by the declared outcome and constraints.

```text
Delta_A = A_required - A_observed
ProposedChange subset-of Resolve(Verified(Delta_A))
```

Four rules are normative:

1. **Evidence before delta.** A current-state claim must be supported by current repository/runtime/contract evidence relevant to the task.
2. **Unknown is not missing.** `UNKNOWN` creates an investigation obligation, never an implementation obligation.
3. **Empty delta stops change.** `Delta_A = empty` yields `NO_CHANGE_REQUIRED`; do not manufacture a refactor.
4. **Closure requires evidence.** Changed code does not close a delta; the declared closing condition must be verified.

## Applicability

Run an Architecture Delta Probe before proposing an architecture-affecting change in an existing project: new or replaced subsystems, services, stores, contracts, interfaces, ownership boundaries, cross-component data flows, runtime responsibilities, or structural refactors.

A bounded implementation that does not change architecture may record `NOT_APPLICABLE`. A greenfield project can have an empty observed implementation, but the probe must still separate required properties from preferred implementation mechanisms and confirm that an equivalent owned capability does not already exist in the repository or platform context.

## Required inputs

The probe requires the smallest sufficient evidence set, not a whole-repository audit:

- **Intent** — desired outcome, scope, success conditions, and material non-goals, expressed independently of a chosen technology or implementation.
- **Observed architecture** — current relevant capabilities, contracts, boundaries, runtime paths, and constraints reconstructed from code, tests, configuration, schemas/contracts, accepted architecture records, and runtime evidence where material.
- **Required properties** — minimum architectural properties necessary to satisfy the intent and binding invariants.
- **Evidence basis** — exact current sources supporting the observed-state claims, with revision/freshness when material.
- **Existing invariants** — contracts, authority boundaries, compatibility requirements, and other properties the change must preserve unless explicitly superseded.

Prefer executable/current evidence over descriptive or historical text when they conflict. A stale document can identify an investigation target but cannot establish current implementation state by itself.

## Architecture Delta Probe

For each required property, classify the observed state as exactly one of:

```text
SATISFIED
PARTIAL
UNSATISFIED
UNKNOWN
CONFLICTING
```

Only `PARTIAL` and `UNSATISFIED` create delta items.

- `SATISFIED` — existing semantics already meet the property; no architecture change is justified for that property.
- `PARTIAL` — some required semantics exist; the delta contains only the missing portion.
- `UNSATISFIED` — admissible evidence establishes that the required property is absent.
- `UNKNOWN` — evidence is insufficient; investigate before designing a change.
- `CONFLICTING` — current evidence disagrees materially; reconcile or refresh the working context before designing a change.

Different implementation technology, naming, package structure, or storage mechanism is not itself a delta when the existing implementation satisfies the required semantics and constraints.

## Architecture Decision Recording

Every accepted new or materially changed architecture-wide decision MUST be recorded in an Architecture Decision Record (ADR) at the repository's existing decision-record owner, not only in a conversation, design proposal or implementation plan. An architecture-wide decision changes a system invariant, responsibility/trust boundary, shared contract, architectural prerequisite, or cross-system composition. Local fixes, semantics-preserving refactors and implementation choices inside an unchanged contract do not require an ADR.

Classify the delta in the existing Architecture Delta Review or Architecture Fit note: `NO_CHANGE` (no architectural decision), `EXISTING_DECISION` (reference the governing ADR or canonical contract), or `NEW_OR_CHANGED` (record the accepted decision in a new or appropriately amended/superseding ADR and link it from the canonical architecture contract and affected plans). Follow the repository's ADR location/index conventions; preserve prior rationale and explicitly mark supersession. Use the ADR for context, chosen decision, alternatives, consequences and migration/qualification boundaries; use the canonical contract for current normative properties and the implementation plan for delivery, not a competing architecture authority.

Do this when the design is accepted and before corresponding implementation; if a new architectural decision becomes necessary during execution, reconcile its existing owners before affected edits and continue independent authorized work. A local experiment or hypothesis is not an accepted architectural decision. Reuse an existing applicable ADR, not another record for the same choice. Use existing plan/architecture lint to check declared classification and references where available; a deterministic check cannot establish semantic consistency or discover undeclared architectural decisions. No additional approval persona, general-purpose ADR database, standalone verification campaign or mandatory ADR for routine changes.

**Compositional feasibility and operational margins.** When a distributed design relies on a resource, timing, availability or recovery limit, trace the load and constraint across the actual interface path, including shared CPU/memory/storage/network, clocks, queues, authority, operator and supplier dependencies where material. Independent component success or separate budgets do not imply an achievable composed budget, independence or fault tolerance: inspect contention, common-mode dependencies and degraded operating modes. Define the workload, measurement point, applicable threshold/margin and contingency at the existing contract owner. Use a bounded real measurement only for a decision-relevant uncertainty; do not impose benchmark quotas or invent numerical limits.

## Development and Verification Economy

Every new or materially changed architectural decision must assess its marginal development and testing time and effort before adoption, including initial implementation and transition, reproducible setup, dependencies and infrastructure, local/serving environment parity, integration and regression coverage, CI/build time, diagnosis, deployment and recurring maintenance. Compare the incumbent and the minimum-sufficient alternative; distinguish one-time from recurring costs and name reusable evidence. A concise qualitative estimate with concrete drivers is sufficient where measurements are unavailable. Quantify only when inexpensive and decision-relevant; do not launch a benchmark merely to justify a design note.

Architectural properties are invariants; implementation mechanisms are substitutable when the applicable properties and binding constraints are preserved. Prefer a single sufficient implementation across environments and shared verification evidence. A named mechanism, custom policy, new service or environment-specific implementation must justify its added lifecycle burden against a current requirement or credible failure and the alternatives. If different host mechanisms are necessary, assess the additional compatibility, maintenance and test surface before adopting them. Do not create infrastructure solely for mechanism uniformity when existing supported alternatives satisfy the required properties.

Cost cannot compensate for a violation of binding correctness, safety, security, integrity, authority or other architectural invariants. Preserve the incumbent protected path until a replacement has applicable evidence; fail explicitly rather than silently downgrade. This consideration belongs in the existing Architecture Delta Review/design/ADR, not a new approval gate, risk ledger, test matrix or measurement campaign. Routine non-architectural fixes remain outside this requirement.


### Prospective Engineering Evaluation

**Prefer comparing feasible implementation paths before investing in redundant implementations.** This extends Development and Verification Economy, not a separate architecture gate, process or mandatory design document. For a materially uncertain engineering choice, first use the current repository, binding contracts, transferred structural invariants and applicable success, failure and negative evidence. A prior solution is reusable only if its material prerequisites and acceptance still fit the present context; an unverified assumption is not an observed architectural property.

Compare distinct plausible scenarios (including the unchanged incumbent and minimum-sufficient reuse path where applicable) against the same intended outcome, binding constraints and observable acceptance. Use existing dependency/impact analysis, computable constraints, estimates and qualified decision evidence to evaluate feasibility, affected interfaces, reversibility, risks and total implementation/verification/maintenance work. State material uncertainty and why a candidate is excluded or selected; do not treat projected outcomes as proved. Use the smallest adequate analysis and the existing owning design/decision record, if one is necessary. Routine bounded fixes, established patterns and settled designs need no formal scenario comparison.

Prefer one sufficient implementation, then verify the real realization. Independent work packages and independent V&V remain valuable; neither is a reason to repeatedly implement the same outcome. Only when a genuinely novel capability has no relevant implementation precedent and consequential uncertainty remains after what-if and reuse analysis, consider an explicitly bounded empirical comparison. Choose the smallest discriminating spike first; parallel complete coding candidates (Best-of-N) are exceptional and require an expected decision-relevant information gain sufficient to justify their implementation, validation and opportunity costs. Novelty alone is insufficient. Transfer applicable findings, including failed candidates, to subsequent decisions instead of restarting from the same ignorance; stop when evidence is sufficient or no material new testable hypothesis remains.

Preserve all binding product and repository constraints, actual execution authority, single accountable execution, independent qualification and required fresh checks. No additional agent orchestration, approval, tooling, ledger, test campaign or experiment is implied. This owner-approved engineering preference establishes no measured performance gain, behavioral evaluation result or release authorization.

## Clean Refactoring and Minimum Sufficient Code

**Default: no legacy compatibility unless explicitly required by the project owner or a binding supported external contract.** When replacing an implementation, converge on the accepted target. Update current consumers and retire superseded code, adapters, configuration, schemas, and mechanism-specific tests after verified cutover. Preserve meaningful data, lineage, recovery obligations and required observable properties; do not keep obsolete implementations just to preserve them. Temporary migration tooling may exist only for the actual cutover or recovery requirement, not as a permanent compatibility path. Do not remove a still-supported external interface or destroy retained data without the applicable authority.

**Prefer simple effective code.** Use the smallest clear native implementation that satisfies the actual requirement. Avoid speculative abstractions, unnecessary try/catch or try/except blocks, catch-all handlers, redundant defensive checks, and silent fallbacks. Handle credible failure modes once at the appropriate boundary; let unexpected failures surface with useful diagnostics. Preserve required cleanup, transactional rollback, authentication, authorization, data integrity, financial safeguards and other binding invariants. Add defensive machinery only when a concrete contract, reachable failure mode or credible threat requires it; reuse existing controls rather than duplicate them. No separate process or evidence artifact is required for routine simple code.

### Replacement and Retirement Across the SDLC

A replacement is an end-to-end lifecycle change, not a second path plus a future cleanup. At design and planning, identify the superseded product entry points, implementation and active consumers (including indirect callers, integrations and operational assets); name the target, data/lineage and recovery disposition, transition order, accountable owner and observable retirement conditions in the existing design and plan. A valid external or data/recovery dependency may require a temporary transition or the smallest supported retained path; record the concrete dependency and its retirement trigger rather than retaining a general fallback.

During implementation and integration, converge current consumers on the target and revise affected verification and operational contracts at their existing owners. Prove the new path in its intended use, including affected data, access and recovery invariants. Once actual target cutover and absence of required active consumers are established, retire the superseded entry points, implementations, adapters, flags, configurations, obsolete artifacts and mechanism-specific checks. Verify removal of the obsolete references and affected regressions; preserve required data, lineage and recovery custody. A replacement is not complete while unjustified legacy paths remain. Record genuinely necessary remaining dependencies and their owner/trigger explicitly; do not delay independent qualified increments, weaken existing safety gates, invent another approval, or run a broad retirement campaign.

### Development Database Disposability

Design development and test environments so their database state is either reproducible from the current canonical bootstrap/fixtures or disposable once durable assets and real obligations have independent custody. Stable test configuration is useful; historical test account IDs, passwords, mock balances, transient sessions and fixture history are not continuity requirements by default. A database version/schema/authority change must align affected installers, role/credential provisioning, fixtures, deployment/CI and verification to the new contract. When incompatible disposable accounts or mock business state block work, bootstrap fresh through current authorized owners, not legacy recovery, compatibility code or restored obsolete privileges. Verify the smallest real clean-bootstrap outcome and repeatability; existing usable environments need not be rebuilt for every run.

Persist durable research inputs, labels/splits, claim-bearing artifacts and decision-relevant results in appropriate external files in existing authorized storage, with sufficient provenance and replay/version pins to read or reuse them without the originating database instance. Export and verify any unique required DB-only evidence before authorized destructive work. Preserve production/retained business data, active work, actual external liabilities, required audit/evidence, credential custody, funding/idempotence and tenant boundaries. Do not treat a test label as proof of disposability or create a new archive/gate just for this rule. Keep genuinely selected migration/recovery/continuity tests scoped and separate from ordinary development bootstrap.

## Verification-First Refactoring

Required properties, not historical implementation or verification mechanisms, are the invariants. When an authorized architectural or behavioral change replaces a mechanism, changes a requirement, or removes a capability, plan the implementation, verification and operational deltas together. Before changing implementation, inspect the affected tests, fixtures, integration/smoke scripts, UAT acceptance, CI/release predicates, deployment and recovery procedures. Include indirect operator prerequisites that depend on a retired mechanism, not just unit tests.

Use the smallest in-place disposition in the existing design/plan: **RETAIN** invariant checks; **ADAPT** affected checks to the independently established target contract; **RETIRE** checks, fixtures and gates that exclusively enforce superseded behavior or unnecessary mechanisms; **ADD** a focused check only for a new or uncovered required property. Update affected verification contracts and executable expectations before corresponding implementation changes. For clear changed behavior, establish a discriminating failing test or acceptance check first when proportionate; for behavior-preserving refactors keep behavioral expectations and passing characterization coverage unchanged. Do not force RED for a pure structural change. Exploratory diagnosis may use disposable probes before committing to a solution; retain permanent regression coverage for the demonstrated successful fix, not failed attempts.

Stage-specific acceptance follows the authorized product stage and actual risks. For example, an explicitly disposable test environment may use a fresh scoped smoke invocation without inheriting commercial historical settlement or receipt prerequisites that are not required there. This does not authorize discarding real obligations, bypassing spend limits, tenant isolation, safety, authority or data integrity, or weakening a valid oracle merely to get green. A changed contract must be explicit and established independently of the implementation result.

Treat revised checks, automation and operational prerequisites as implementation deliverables, not later cleanup. Reuse valid evidence and verify only affected properties on the real resulting path. Completion includes retirement of obsolete mechanism-specific code/tests/gates and alignment of maintained smoke/UAT/deployment procedures; do not add a new matrix, approval gate, test campaign or standalone plan. Routine fixes use existing TDD triage.

## Minimal delta record

Keep the record proportional to the work. It may live in the design/spec rather than a separate artifact.

```text
Architecture Delta Review
Intent: <solution-independent outcome>
Evidence basis: <current code/contracts/tests/runtime/docs used>
Observed architecture: <relevant current capability/boundary>
Required properties:
  R1 <property> -> SATISFIED | PARTIAL | UNSATISFIED | UNKNOWN | CONFLICTING
Verified delta: <only PARTIAL/UNSATISFIED gaps>
Scope fence / does not change: <existing owners and boundaries preserved>
Development/test impact: <incumbent vs smallest sufficient alternative; one-time/recurring effort, environment parity, evidence reuse, reason for added burden>
Verification/operational delta: <affected checks, fixtures, smoke/UAT/release gates and procedures; retain/adapt/retire/add; update before corresponding implementation>
Replacement/retirement (if applicable): <superseded path and actual consumer/dependency; target and data/recovery disposition; transition, owner and retirement evidence/trigger>
Closing evidence: <observable proof for each delta item>
Disposition: <one value below>
```

Allowed dispositions:

```text
PROCEED_WITH_DELTA
NO_CHANGE_REQUIRED
INVESTIGATE_UNKNOWN
REFRESH_CONTEXT
REDUCE_SCOPE
CONFLICTING_EVIDENCE
NOT_APPLICABLE
```

Only `PROCEED_WITH_DELTA` permits architecture-changing implementation work. `NOT_APPLICABLE` permits ordinary non-architecture work to continue. `NO_CHANGE_REQUIRED` is a successful terminal result, not a failed design exercise.

## Admissibility checks

Before `PROCEED_WITH_DELTA`, all of the following must hold:

1. current-state evidence is sufficient and fresh for the affected architecture surface;
2. intent is separable from the proposed solution;
3. every required property has a classification;
4. no `UNKNOWN` or unresolved `CONFLICTING` property is represented as a missing capability;
5. the delta is non-empty;
6. every proposed change resolves at least one verified delta item;
7. every delta item has an observable closing condition;
8. existing invariants are preserved or explicitly superseded by the governing requirement;
9. the proposed scope does not exceed the smallest evidence-supported change envelope;
10. development and verification impact is assessed proportionately, and any added lifecycle burden is justified without weakening binding properties;
11. applicable verification and operational deltas are identified before implementation, with the order and necessary retirement bound to the target contract.

If a nearby cleanup, abstraction, dependency replacement, or refactor does not satisfy a delta item or block its closure, classify it as follow-up debt rather than expanding the current architecture change.

## Failure cases

- **Architecture by assumption** — design begins before current-state reconstruction.
- **Duplicate capability** — a new subsystem duplicates an existing semantically adequate owner.
- **Lifecycle-cost blind spot** — a locally beneficial mechanism is made mandatory without considering downstream development, environment divergence, recurring regression or maintenance costs.
- **Technology-driven delta** — a preferred database/framework/package is treated as a requirement without an unmet property that demands it.
- **Stale-state delta** — the gap existed historically but current implementation already closed it.
- **Unknown presented as missing** — absence of evidence is turned into implementation work.
- **Over-delta refactor** — a bounded gap is used to justify a broader rewrite.
- **Zero-delta work** — the system already satisfies the requirement but work continues for activity's sake.

## Relationship to other Livingware contracts

Architecture Delta answers **what must change**. It precedes Engineering/Verification Impact Analysis, which answers **what may be affected and what evidence is sufficient to falsify the implementation claim**. IA-before-UI remains a specialization for user-facing information architecture and runs when the verified delta includes a material UI/IA change.

```text
Working context / current evidence
  -> Architecture Delta Probe
  -> minimal candidate change
  -> impact analysis and verification/operational delta
  -> update affected verification contracts
  -> implementation
  -> verification
  -> delta closure
```

The probe is a machine-verifiable structural gate, not a default human-approval checkpoint. Reuse current Working Context and repository evidence; do not introduce a new durable ledger, architecture service, or mandatory whole-repository scan merely to implement this policy.
