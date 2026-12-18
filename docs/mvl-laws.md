# Livingware Engineering MVL Laws

These laws sit under the Minimum Viable Loop (MVL) principle and define cross-cutting product and architecture invariants. Skills may add domain-specific guidance, but must not weaken them.

**Foundational design rationale:** [Semantier Design Philosophy — Invariance-Centric Complex Systems Engineering](https://github.com/chris-han/semantier-runtime/blob/main/docs/canonical/design-philosophy.md), particularly responsibility and goal determinacy, freedom of paths and processes, minimal procedural constraint, and prospective freedom / retrospective lineage. Livingware applies these ideas as project-independent engineering principles: preserve binding requirements and observable acceptance properties, allow substitutable implementation paths, and make a procedure mandatory only where its necessity follows from an applicable legal, authority, safety, security, integrity, correctness, or business-control requirement. Learned or preferred workflows are not binding merely because they have worked before. Existing explicit user and repository requirements remain binding. This is a design-rationale citation, not an installation dependency, a new gate, or an import of Semantier runtime policy; Livingware retains ownership of its engineering contracts.

## MVL Law 1 — Fast-to-Aha: ambient governance, interruptive only by exception

Preserve governance as an explicit safety and authority boundary, but do not make it the default blocking interaction for exploration, context formation, comparison, preview, reversible local work, or other low-risk paths. Form the useful working context and expose the useful result first. Keep the gate present, recorded, inspectable, and default-pass.

Escalate to an explicit interruption only when a deterministic trigger protects a real boundary: material risk, contradiction, missing mandatory evidence, permission or tenant-boundary failure, consequential external action, authority escalation, irreversible/destructive action, or mutation/admission/activation of higher-authority semantics.

Passing a low-risk gate never grants consequential-action authorization or higher-tier semantic authority.

> Governance should be ambient by default and interruptive only by exception.

Review question: if an approval step delays the first useful result without changing risk, remove or default-pass it.

**Uninterrupted JTBD and retrospective audit.** Automatically retain necessary governance-relevant authenticated actions, context, state/version changes and evidence through existing owners behind ordinary authorized use. Audit is system work, not an extra user task. An unambiguous apply, save, selection or recorded consent establishes only the choice actually expressed; viewing, silence or unrelated use is not acceptance, and acceptance is not independent verification or external authorization. Use minimal confirmation when material intent must be resolved; formal approval only when binding law, policy or explicit requirements mandate it. Preserve required protected-action controls, integrity, durability, privacy and purpose-limited retention; no indiscriminate surveillance or new approval/audit subsystem solely for traceability.

### Governance necessity test

Governance serves the authorized business outcome; it is not an independent objective. When an existing control obstructs a required journey, identify the actual invariant, its binding authority and material failure consequence. Distinguish a normative procedure required by law, policy, security, rights or necessary business control from an instrumental procedure that can be replaced. Prefer the least restrictive mechanism that preserves the required assurance: deterministic checks for computable properties, source-grounded agent reasoning for residual judgments, and automatic attributable evidence and retrospective lineage. Do not turn technical qualification into human approval or require distinct accounts merely because internal states or responsibilities differ.

Independent assurance means a justified basis that does not simply accept the candidate's own unsupported assertions; a different actor, model or account alone is not evidence of correctness. Where the applicable project authority permits, automate qualification and internal transitions within existing delegation once substantive evidence, scope, risk and authority predicates pass. Resolve administrative authority through the existing authenticated ownership and permission model; do not invent roles, signers or grants. Require human intervention or separation of duties only when a binding requirement or genuinely nondelegable material judgment demands it. Preserve research independence where it is part of the measurement contract, and preserve real institutional, legal, financial, security and consequential-action controls.

If an existing mandatory procedure is unnecessarily restrictive, assess the minimum sufficient correction through the existing architecture/requirement owner and change the owning contract and affected implementation under applicable authorization. Do not silently bypass a binding control, lower evidence standards, fabricate independent review, or treat technical qualification as legal or institutional authority. Apply this reasoning in ordinary diagnosis and design, not as a new checklist, approval stage, subsystem or universal preflight.

#### Authority sufficiency and institutional self-check (AI-native organizations)

**Authorization is a property of the actual principal, action and scope, not of the number of approval steps.** An explicit, unambiguous instruction or operation by the authenticated principal who already holds the relevant authority is sufficient authorization for that action, unless a binding requirement mandates an additional decision or procedure. An agent acting within that principal's established delegation does not need the same principal to reapprove through a different title, account, request form or ceremonial handoff. Role names describe responsibilities; they do not necessarily imply distinct people. Apply standing delegation first. Neither a model's claim of authority nor an instruction from an unverified or unauthorized party establishes authority; an authorization decision does not provision missing operating-system privileges, credentials, or access.

Treat the **Governance Necessity Test as an organizational self-check**, not just an engineering technique. An AI-native organization should reflect on its own controls whenever a required outcome is blocked, a new mandatory procedure is proposed, or recurring friction is observed in normal review or learning. Its agents should ask:

- What authorized outcome and binding invariant does this control protect? Which actual failure would follow without it, and how material is that risk in the current scope?
- Is the accountable principal already authorized, and is the specific decision already expressed or delegated? Is the missing input truly authorization, operational capability, independent evidence, or only a prescribed representation of one of them?
- Does the control add a distinct protection beyond the existing native checks, evidence and authority model? Could a simpler automated or substitutable mechanism preserve the same property?
- Is the marginal risk reduction proportionate to delay, human interruption, coordination, complexity and long-term maintenance? Does an exception depend on real legal/institutional requirements, third-party rights, segregation of duties, or a nondelegable decision?

Retain necessary controls; automate or consolidate redundant procedures; replace or retire mechanisms that no longer serve a binding property through their responsible owner. Escalate only an actual missing authority/capability or a material nondelegable decision. Record the rationale and results proportionately in the existing owner, not in a separate approval system. An agent may diagnose and recommend a governance change but cannot expand its own rights or silently bypass a current enforceable boundary. For example, a sole authorized release owner's explicit deployment instruction needs no second human release approval; exact artifact identity, execution access, shared-state/concurrency protection, relevant health and rollback evidence remain distinct operational properties. A root-owned handoff file is a possible implementation, not an invariant in itself. Missing OS permission is a capability blocker, not missing owner consent.

This is an ongoing institutional learning principle: learn to remove unnecessary restrictions while preserving accountable authority, real safety/security, substantive verification, and retrospective lineage. Do not introduce a mandatory self-check form, review meeting, second agent, polling loop, new runtime subsystem, or approval gate merely to apply it.

### Responsibility-centric distributed execution

**Centralize accountability, decentralize cognition and execution.** One integrated goal has one accountable lead (Master Agent), with the final acceptance, critical path, shared-state coordination and integration responsibility retained by that lead. Scale knowledge, intelligence, context and execution through bounded delegation to subagents, not by multiplying independent goal owners. Give delegates the outcome, constraints, relevant context and owned mutation scope; leave ordinary local decisions and recovery to them. They need no separate governing plan, release ceremony or repeated approval for work already delegated. Preserve genuinely independent objectives, authority and required independent assurance as distinct responsibilities; a separate agent alone does not establish independent evidence.

Choose a single agent for simple work, cohesive subagent work packages for an integrated goal when useful, and independent peer agents only for genuinely independent responsibilities or assurance. Derive concurrency from actual dependency and shared-resource constraints. Optimize elapsed critical-path time and total cost to a verified outcome, including context reconstruction, waiting, handoffs, builds, reviews and rework. Do not maximize agent count or minimize a local metric at the expense of delivery. One owner coordinates shared mutations; do not serialize independent read-only or isolated work unnecessarily. Ordinary bounded delegation may proceed under applicable standing authorization and resource limits; separate competing implementations or expanded scope require the applicable authorization described in [executing-plans](../skills/executing-plans/SKILL.md#parallel-implementation-and-candidate-authorization). Host restrictions and user/repository authority remain binding. Reuse native delegation and existing state; no new coordinator, scheduler, tracker or approval procedure.

### Engineering execution: first real loop before breadth

For a product or integration MVL, implement toward the smallest real user journey rather than building unrelated breadth. Implement only the minimum sufficient native capability required by the original hypothesis and acceptance predicates: reuse existing owners and evidence, extend only a demonstrated material gap, and defer adjacent capabilities. Minimum implementation does not mean reduced verification, authority or safety. A newly discovered dependency is a candidate for necessity assessment, not automatic scope or implementation authority; if an accepted criterion itself needs changing, resolve it with its existing authority owner. No new gate or artifact is implied. **Acceptance criteria define the finish line, not the execution order.** Apply [goal-level E2E, task-level focused verification](verification-impact-analysis-v1.md#goal-level-e2e-task-level-focused-verification): finish the implementation task list with focused tests, then run one consolidated real-UI campaign on the integration-ready candidate before declaring the goal achieved.

An early bounded real-path diagnostic smoke is justified only by a named unresolved boundary risk or an explicit requirement; it is not a default milestone or a full E2E prerequisite for every task. Keep necessary authentication, tenant, authority, safety, data-integrity and dependency checks early. Never fake internal components or weaken a boundary to get a pass.

On failure, repair the failed seam and rerun the affected journey or checks rather than expanding the plan or repeating unrelated evidence. First-loop success is progress, not goal completion; all required acceptance and integration conditions still apply.

### Derivable prerequisites are work, not blockers

**Generate missing technical artifacts from available authoritative inputs rather than treating their absence as an external dependency.** Perform one bounded lookup at the canonical owner or documented location when reuse is plausible. If no valid artifact exists and the contract, required inputs and delegated execution capability are available, construct the minimum sufficient artifact, validate it through the existing consumer or preflight, and continue toward the goal. Absence of a dedicated generator is not itself a blocker; use the documented contract directly. Do not prolong discovery without a material unresolved question, create another subsystem for a one-off artifact, or hand off work merely because an intermediate file is absent.

Distinguish derivable technical inputs (such as deployment request packets, manifests and configuration) from non-derivable facts (such as independent evidence, historical receipts, credentials and authorization). Never fabricate the latter, guess missing authoritative values, overwrite immutable evidence, or circumvent protected execution boundaries. If construction or consumption is genuinely unavailable, identify the exact missing input, capability or authority and continue independent authorized work. Preserve existing integrity, scope, validation and rollback requirements. This is an execution principle, not a new gate.

### Goal-preserving recovery and blocker levels

**A failed execution path is not a failed goal; a blocked gate is not permission to stop all work.** Keep the original acceptance contract and authority boundaries fixed while adapting the implementation, including safe alternatives not enumerated in an initial Plan A/B. Label a failed approach `PATH_FAILED`, a presently unprovable gate `GATE_BLOCKED`, and an entire execution `GOAL_BLOCKED` only after checking that no independent, authorized, dependency-ready action still materially advances the outcome. When external credentials, funding, supplier availability or approvals block a real E2E result, implement and verify any remaining independent source/tool/authorization work rather than claiming an E2E pass or declaring premature whole-goal STOP. Do not search indefinitely or exceed an explicit scope, spend, authority or real-world safety limit.

**STOP requires exhaustion evidence**, not a long process report: in the existing plan state the exact unmet gate, the protected missing dependency, the compliant alternatives considered, and why no useful authorized work remains. A bounded experiment with a predeclared negative or inconclusive terminal may close at its declared predicate without claiming the larger product goal. Follow [executing-plans](../skills/executing-plans/SKILL.md#goal-preserving-recovery--stop-has-the-burden-of-proof) for the compact execution contract.

### User Intervention Necessity Test

User intervention is a scarce input, not a generic workflow gate. Apply standing user delegation first. A running plan or workflow may interrupt the user only when all three are true:

1. **The next required action cannot proceed autonomously** — progress genuinely depends on input or action the agent cannot supply itself.
2. **The blocker is not already delegated or recoverable** — it cannot be resolved from standing authorization, binding spec/policy, observed evidence, executable verification, established convention, a safe reversible default, retry/debug/replan within scope, or another already-authorized path.
3. **The missing capability is genuinely user-owned** — for example subjective product intent, non-delegable legal/compliance judgment, authority for a consequential external/production action, access or credentials that only the user can authorize through a supported secure mechanism, sensitive-data disclosure, or an irreversible/destructive operation.

Before asking, state the exact missing input or action, why autonomous recovery is exhausted, the material consequence of guessing, and what would unlock progress. Otherwise make the smallest reversible in-scope ruling or recovery action and continue.

User intervention is **not** required merely because a phase ended, a checkpoint or review completed, tests passed or failed, remaining gates exist, a task is incomplete, a browser/service fixture still needs to run, a technical design choice is required, or ordinary uncertainty can be reduced by inspection, testing, debugging, rollback, or a reversible implementation choice.

Progress reporting is observational, not a synchronization barrier. For long-running work, concise updates may report a meaningful milestone, material finding, or recovery-state change, but execution continues immediately afterward unless this test is satisfied. Do not turn routine updates into “should I continue?” checkpoints.

A predeclared negative or inconclusive terminal disposition is not a blocker. When its terminal predicate is satisfied by evidence, close the plan with that disposition rather than asking whether to continue.

## Canonical development baseline and local-first publication

Use the repository's designated canonical development branch (normally `main`) as the explicit base for new development worktrees, synchronized with its remote before creation. Reconcile material divergence in existing development checkouts before further implementation or integration; preserve independent work and stable qualified candidates. Shared ancestry alone is not alignment. Release branches consume verified canonical development source and retain only authorized product differences. Apply, validate and commit changes locally before remote publication when the project requires local-first operation; explicit owner-authorized exceptions remain valid. Do not impose blanket rebases, global freezes or duplicate approval gates.

## Verification at the point of consequence

Place each verification at the earliest reliable boundary that directly controls its actual risk, rather than repeating it at every incidental workflow event. Prefer build-context checks in the actual image build preflight, migration checks at migration preflight, and packaging integrity checks at packaging. Preserve independent source-integration, security, legal and release requirements; retire redundant CI only after equivalent coverage is established for maintained entrypoints. Reuse the existing check and fail before the consequential action. Do not add new infrastructure, weaken necessary protection, or run expensive builds merely to prove a relocated deterministic check.

## Plan integration and retirement

[Plan integration and retirement](../skills/finishing-a-development-branch/references/plan-integration-and-retirement.md)
owns the default local integration/cleanup authorization, exception provenance,
negative-outcome evidence retention and completion evidence. It is packaged with
the skills so installed plugins can resolve the same policy as source checkouts.
