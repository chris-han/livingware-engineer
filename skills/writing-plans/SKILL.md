---
name: writing-plans
description: Use when you have a spec or requirements for a multi-step task, before touching code
---

# Writing Plans — Minimal Executable Contract

**Enter:** accepted requirements/design require a genuine multi-step implementation plan. **Do not activate for an already specified bounded reversible fix, routine debugging, or a completion claim.** Design judgment belongs to `brainstorming` before planning; active implementation belongs to `executing-plans` afterward; verify only on the actual completion boundary.

## Purpose and authority

Write the smallest plan that names affected owners/files, dependencies, current behavior, necessary delta, tests, user-visible goal and exact **authorized stopping criterion**. Record permitted **terminal dispositions** near the top. For long or resumable plans, keep the current execution frontier there too: outstanding acceptance, valid evidence references, current owner/source/environment pins, blocker and next dependency-ready action. Maintain this in place, not as an additional tracker. The plan is a completion contract; a task PASS, sprint, test or code commit is non-terminal unless its declared outcome is actually met.

Preserve one mutable plan in the repository's declared authoritative checkout/location (default `docs/superpowers/plans/YYYY-MM-DD-<feature>.md` only if no project policy specifies otherwise). Execution/worktrees are separate. Reuse existing requirements/specifications and source evidence by reference, not by copying chat, logs, whole tests or a second task ledger.

## Goal continuity

Use `/goal` only when establishing a genuinely new authorized outcome or explicitly replacing an existing goal/acceptance contract. A work package, intermediate bearing, blocker repair, priority change, correction, handoff or resume within the same goal is an ordinary instruction, not a new `/goal`. Preserve the outer goal, acceptance and valid evidence; revise the plan rather than reset the goal. A separately authorized independent outcome may have its own goal. Do not infer new authority from syntax.

## Execution topology

For an integrated goal name one accountable executor, the work breakdown, material dependencies, shared mutation surfaces, and the integration boundary. Plan concurrent deterministic tools only where dependency and resource constraints permit. Preserve independently authorized peer objectives and review ownership; do not plan agent delegation.

For materially coupled work, the accountable lead owns global goal breakdown, independently verifiable work packages, acceptance properties, AND/OR dependencies, priorities, resource conflicts and integration. Compute the ready frontier and identify useful parallel work rather than ask each executor to reconstruct the global plan. Prefer the installed Semantier Core CLI's supported dependency operations when available and applicable (see [knowledge-engineering](../knowledge-engineering/SKILL.md#optional-semantier-core-cli)); otherwise use the [computational dependency operator](references/computational-dependencies.md) directly. Both use the existing authoritative plan; do not compute the same projection twice or create another task store. Keep semantic discovery and authority with the accountable lead; omit the computational block for simple plans. Readiness is not authorization. Distinguish bounded project deliverables from ongoing business responsibilities, recurring work and cross-cycle resource constraints when material. Do not invent unsupported CLI commands.

## Plan minimal frontier

- **What is known:** current owner and real call path; checked source, usable fixtures, already qualified evidence and exact claim limitations.
- **What changes:** smallest source/contract delta and applicable implementation/testing owner; name any real integration and changed downstream caller.
- **What unlocks expansion:** a demonstrated error, changed contract, unknown owner, protected boundary or material risk. No speculative repo-wide search, new infrastructure or hypothetical test campaign.
- **Which surface:** distinguish user-visible frontend/product and delivery phase from implementation host, browser and platform-specific acceptance. Never imply a Windows/native capability from a web-only test or file format.
- **Requirements:** preserve effective accepted requirements and constraints; when materially unclear use [requirements workflow](../requirements-clarification/references/requirements-workflow.md), not an automatic elicitation round. When an existing authoritative behavioral spec has an accepted material change, reference the affected requirement delta and acceptance observations at their owner; map to applicable existing tests/results before adding any verification task. Ensure each applicable approved user-visible requirement has an observable acceptance condition in the owning plan or referenced acceptance contract; for cross-component behavior, bind it to the existing continuous user journey, including material state transitions. Do not copy specs into the plan, mandate scenarios for unchanged requirements or add a spec-validation phase.

## Applicable engineering checks

### MVL and user value

For real product features, define the smallest user task, target user and first useful result, value hypothesis, eligible evidence, feedback/recovery, and a bounded outcome claim. Apply [MVL Law 1](../../docs/mvl-laws.md#mvl-law-1--fast-to-aha-ambient-governance-interruptive-only-by-exception) to the implementation frontier and user journey. Low-risk exploration stays Fast-to-Aha/default-pass. Maintenance/security/internal deterministic fixes may record `MVL: NOT_APPLICABLE` without inventing business evidence. Only value/market-pull claims need [product value validation](references/product-value-validation.md), if that reference is actually present and applicable.

### Architecture and UI

For a material architecture/cross-owner/storage change, apply `docs/architecture-delta-principle.md` and bind the verified delta to tasks. Apply [Architecture Decision Recording](../../docs/architecture-delta-principle.md#architecture-decision-recording) before plan activation; reference accepted architecture at its owner rather than defining it in the plan. UNKNOWN is an investigation, not proof of missing architecture; `NO_CHANGE_REQUIRED` never creates implementation scope. Carry the accepted [development/test impact](../../docs/architecture-delta-principle.md#development-and-verification-economy) into actual implementation and affected verification tasks; reuse supported environments and evidence, avoid unnecessary divergent configurations or test lanes. Reopen design only when a material new dependency or lifecycle cost changes the accepted choice. For material UI task-flow/IA work, follow `docs/ia-before-ui.md` and `frontend-design`; record `GO_FOR_UI | REVISE_IA | NOT_APPLICABLE` in the plan, reusing existing IA for unchanged paths. Do not preload the UI craft tool merely because the plan mentions a UI stage.

### Verification Impact Analysis

For a material refactor, mechanism replacement, requirement or release-stage change, apply [Verification-First Refactoring](../../docs/architecture-delta-principle.md#verification-first-refactoring). Plan implementation, verification and operational deltas together at their existing owners. Inspect affected tests, fixtures, smoke/UAT, CI/release gates and deployment/recovery procedures, including indirect operator prerequisites. Name the small RETAIN/ADAPT/RETIRE/ADD disposition and order the affected executable expectation/acceptance-contract updates **before** corresponding production implementation tasks; keep invariant behavior tests unchanged. Include removal of obsolete tests, gates and procedures in the same change, not a later cleanup campaign. No new matrix, approval or spec duplication. Tests for uncertain exploratory hypotheses follow TDD triage instead of becoming permanent prerequisites.

Allocate each required check to the cheapest environment that can actually prove its claim, following [Marginal assurance across delivery stages](../../docs/verification-impact-analysis-v1.md#marginal-assurance-across-delivery-stages). For compatible containerized delivery, qualify locally, promote the exact artifacts, then run a bounded integration smoke on the serving target; name genuine target-specific checks only. Reuse valid regression/UAT results across phases, and update obsolete verification gates before implementation. Choose tests by the actual changed production impact radius (R0–R3), not diff size. For multi-component goals, identify the material integration dependencies and existing maintained target early; use VIA's [impact-driven asynchronous scheduling](../../docs/verification-impact-analysis-v1.md#impact-driven-asynchronous-continuous-integration) when affected evidence warrants it. Do not require a full integration environment or job for a bounded local fix. Focused behavior/component checks run during implementation. Required real-component and browser verification runs at the goal/integration boundary, normally as **one consolidated E2E campaign** on the integrated candidate; rerun only failed/invalidated paths. Retain security/authority and actual final-acceptance requirements. Link [Verification Impact Analysis](../../docs/verification-impact-analysis-v1.md) only for unresolved scope; do not create per-PASS receipts or parallel coverage matrices.

For material AI-context changes, bind the actual effective-request baseline, matched workload and model/configuration, measurable efficiency target and capability-preservation criteria. Reuse [Minimum Sufficient Context](../using-superpowers/SKILL.md#context-cost-discipline) and existing tests; include provider-free payload attribution or comparison before costly model runs. Keep product-specific budgets at their owning contract, not in generic skills.

### Preconditions, risky transitions and cost

A genuinely new dependency must be named/pinned and its minimum real behavior proven before consumer code relies on it; do not build a fake in-repo replacement. For cross-owner/high-risk, asynchronous, native-lifecycle, tenant/identity, or irreversible changes, do one bounded [pre-execution failure review](references/pre-execution-failure-review.md); skip for routine local edits. Autonomous tests, reversible decisions and ordinary repair are not user-approval gates.

## Plan output and handoff

Tasks should be independently testable, preserve source/owner and relevant dependencies, and converge on the real user outcome. Reuse an existing plan/review block; add only applicable scope, risk, architecture, IA and acceptance deltas. Do not mechanically fill template sections or write a standalone plan for each micro-step. For detailed template options, scope decomposition and exceptional requirements, read [planning reference](references/detailed-plan-workflow.md) only when actually needed.

**At the planning exit:** save the one authoritative plan, freeze current owner/requirements/evidence references, the integration target, target surface, stop/disposition conditions and execution authorization. A separate activation prompt for a new goal states only the verifiable outcome and points to the authoritative plan; continuation instructions preserve the existing goal without `/goal`. Do not duplicate skill procedures, history or checkpoints in prompts. Then leave this skill and invoke `executing-plans` only when actual implementation begins. Do not load final verification or branch retirement before that state.
