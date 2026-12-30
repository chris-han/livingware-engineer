---
name: systematic-debugging
description: Use while an unexplained bug, test failure, regression, performance anomaly, or unexpected behavior requires root-cause investigation. For bounded/local failures, do not also activate repository-graph discovery unless direct source inspection leaves material relationship uncertainty.
---

# Systematic Debugging

## Lifecycle

Entry: an observed failure is still unexplained.
Exit: root cause and affected behavior are sufficiently established, or diagnosis-only work is complete.

After exit, stop carrying this workflow forward. Hand off only compact diagnostic state to the next workflow selected by the user's task. Re-enter only when new contradictory evidence makes the failure unexplained again.

## Core invariant

Do not fix before evidence establishes the root cause.

The minimum contract is:

1. establish the smallest reliable observation or reproduction;
2. inspect the directly implicated error/output/source/recent change;
3. localize the current uncertainty;
4. choose one falsifiable hypothesis and the cheapest safe distinguishing probe;
5. trace bad behavior to its source rather than patching a downstream symptom;
6. keep diagnosis separate from implementation authority.

If the issue is not reproducible, external, timing-dependent, or environmental, state the evidence and uncertainty instead of guessing.

**Uncertain effects:** A timeout, lost response or interrupted observation is not proof that an operation failed. For a consequential or costly operation, inspect its authoritative effect state, request identity and existing checkpoint before retrying. Reuse verified completed effects; retry only when absence of the effect or the existing idempotency/recovery contract makes the retry safe, within original authorization and budget. If outcome remains ambiguous, retain its state and route recovery to the effect owner; do not duplicate the operation or restart verified stages.

## Research before reinvention

For nontrivial problems in an established technical domain (for example database performance, networking, concurrency, distributed systems, or browser automation), consult authoritative technical documentation and, where useful, credible engineering case studies or maintained implementations early, before committing to a diagnosis or custom correction. Use exact technology/version and observed symptoms to identify known failure modes, established measurement methods, and reusable solutions. Check whether the same mechanism and assumptions apply locally; external evidence narrows hypotheses, but actual observed behavior and a distinguishing probe establish the root cause. Prefer the smallest compatible native or existing solution over rediscovering known mechanisms or introducing new infrastructure.

Keep this lookup proportionate to the unresolved decision. Direct inspection is sufficient for obvious or already understood local defects; reuse applicable prior research, and stop once the relevant alternatives are understood. If sources are unavailable, disclose the limitation and continue with bounded local evidence where feasible. This is part of debugging, not a separate research phase, mandatory literature survey, approval gate, report, or reason to delay urgent reversible recovery. Route genuinely substantive research through `research-methodology` rather than duplicating it here.

## Container-observed failures

When a failure is first observed in Docker or hosted infrastructure, preserve the original container evidence and request identity, then reproduce the implicated behavior through the closest equivalent local server path before changing or redeploying containers. For transport or service interactions, a unit test alone is insufficient: add or run a focused local server regression at the failing boundary, verify the correction locally, and only then perform one coordinated container verification.

Skip local-server reproduction only when evidence establishes that the failure is specific to the container or orchestrator boundary, such as image contents, container networking or DNS, mounts, runtime identity or permissions, service discovery, or orchestration state. Record that distinguishing evidence; do not use the exception merely because the original symptom appeared in Docker.

## Recurring integration blockers

Consume the existing runner's candidate-bound failure evidence; distinguish product defects from environment/bootstrap drift, ownership conflict and genuinely unavailable authority or access. When a blocker recurs without changed inputs or new evidence, do not repeat the unchanged probe: identify the shared prerequisite and repair it through its existing authorized owner, choose a smaller compliant path, or record the exact external dependency. Reassess VIA impact and rerun only failed or invalidated paths; a local bug fix does not automatically trigger shared integration. See [impact-driven asynchronous integration](../../docs/verification-impact-analysis-v1.md#impact-driven-asynchronous-continuous-integration).

For a material repeated build/hash/install failure or unexplained cost, use the [bounded failure experiment](../executing-plans/references/expensive-artifact-preflight.md#bounded-failure-experiment): one falsifiable hypothesis/variable, observed effect state, cheapest distinguishing trace, and explicit stopping criteria. Reuse already captured events, stop variants when the hypothesis fails, and do not repeat the same expensive run on unchanged inputs.

A retry must be safe under the actual effect and authorization contract and chosen to obtain new distinguishing evidence or eliminate a credible hypothesis (including a materially changed prerequisite); consume the observation before deciding again. If the same limiting condition persists without material progress, apply [decision-boundary recovery](../executing-plans/SKILL.md#goal-preserving-recovery--stop-has-the-burden-of-proof) at the owning plan or earlier decision instead of narrowing the search around an untested assumption.

**Repeated test-state recovery after migrations:** Separate genuine retained-data recovery from obsolete environment assumptions. If missing/stale test identity, credentials or mock Billing block an otherwise authorized disposable environment, correct the shared bootstrap and affected engineering scripts to the current architecture; prefer fresh owner-scoped provisioning over restoring historical state or obsolete permissions. Apply [Development Database Disposability](../../docs/architecture-delta-principle.md#development-database-disposability), preserve external obligations and independent research evidence, and verify the real bootstrapped path rather than repeating ad hoc recovery.

For failures sharing a probable root cause, shared state or unstable interface, keep diagnosis and necessary repairs with one accountable lead or bounded implementer. Delegate distinct falsifiable probes only where useful and authorized; consume the result instead of re-running it by default. If repeated handoffs return the same defect, consolidate that defect with its existing owner and change the hypothesis or execution path, not the number of agents.

## Tool economy

For bounded/local failures, use directly implicated tests/source/errors/diffs first. Add graph/index discovery only after direct inspection leaves a material caller/dependency/ownership question unresolved. Prefer focused commands and bounded results.

Executable mechanics remain owned by their scripts/tests. For example, `find-polluter.sh` is an operator; this skill decides when it is relevant but does not duplicate how it works.

## Progressive disclosure

Load only what the current state needs:

- `references/workflow-routing.md` when the next debugging state/branch is non-obvious;
- `root-cause-tracing.md` for deep call/data-flow tracing;
- `condition-based-waiting.md` for timing/race failures;
- `defense-in-depth.md` only after root cause is known and layered validation is justified;
- `references/detailed-playbook.md` only when the compact contract is insufficient for a complex, repeated, browser-specific, or high-risk investigation.

Do not preload a future implementation or completion workflow while diagnosis is unresolved.
