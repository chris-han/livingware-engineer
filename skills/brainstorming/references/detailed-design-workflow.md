# Brainstorming detailed design workflow (conditional reference)

The entry and authority boundaries are in `../SKILL.md`. Read only the sections relevant to an unresolved architectural design decision; this file retains the earlier full process/checklists for deep design work, not a mandatory second skill or new tracker.

# Brainstorming Ideas Into Designs

Help turn ideas into fully formed designs and specs through natural collaborative dialogue.

Start by classifying how much process the request needs, then work through your path: understand the context, compare reuse and build choices, and resolve any material design or authority decision still open.

Architecture design is not a parallel unguided mode. Reclassify when a conceptual or research discussion begins proposing code-level contracts, interfaces, services, stores, objects, or subsystems for a real project. In an existing repository, inspect the current project state and apply the Architecture Delta Probe in `docs/architecture-delta-principle.md` before proposing an architectural change, so an already-owned contract or subsystem is reused rather than redesigned from first principles. Purely conceptual research remains outside this workflow until a project design decision exists.

## Requirements Elicitation and Clarification

When eliciting or reconciling material requirements, apply [the shared requirements workflow contract](../../requirements-clarification/references/requirements-workflow.md) before treating the basis as settled. Preserve original asks, distinguish contradictions from ambiguity or scoped exceptions, and carry accepted decisions plus remaining questions into design. Use the standalone `requirements-clarification` entry when clarification itself is the current task; this skill retains software-design ownership. Read the continuity section when the work spans sessions or waits. Do not add an interview or approval gate to a clear bounded request.

## Authorization Boundary

For an explicit, fully specified, reversible bounded implementation request, the request itself authorizes the described change. State the approach briefly and proceed through affected tests; do not require another approval turn or a new plan/spec document.

Ask before implementation when a material design choice remains unresolved or the work expands scope, authority, security risk, destructive effects, or irreversible external actions. Architectural work still follows design approval below. Approval of an inspection or spike does not authorize keeping or deploying its experimental code.

Product governance is a separate boundary: low-risk exploration and previews should remain default-pass; preserve actual authority and consequential-action requirements.

## Three Paths

Classify the request before choosing the amount of process. Briefly explain the approach when useful; do not add a classification-only turn:

- **Spike** — a feasibility question ("can we...", "is it possible...", "quick and dirty is fine") whose output is an answer, not code you keep. For an explicitly requested safe, read-only probe, state what you will check and proceed; seek approval for consequential experiments. No design doc, no spec file. Report findings as a recommendation; anything you built stays labeled throwaway.
- **Bounded** — a well-scoped change to code that already exists in this repo: a new flag, a small endpoint, a one-file fix. Understanding the kind of app is not enough — bounded means the flow you are changing is already here to read. If there is no existing flow to change, the task is not bounded. Resolve missing information that materially affects the change. Present a short approach in chat and apply the Authorization Boundary above; an already specified, reversible request does not need another yes. No spec file, no implementation plan document.
- **Architectural** — new projects, new subsystems, changes that restructure how components fit together or alter interfaces others depend on. Follow the full process: questions, Architecture Delta Probe, approaches, sectioned design, written spec, then the writing-plans skill.

Choose the least process justified by observed scope and risk. Reclassify when new evidence changes those facts; pause for approval only when the Authorization Boundary requires it.

## UI Design Starts With IA

When any path involves UI design or review, apply `docs/ia-before-ui.md` before proposing detailed visual composition or choosing components. Establish or revalidate the JTBD and cognitive-work allocation, then the task flow, semantic owners, state/recovery and responsive hierarchy; only then map the IA to current `DESIGN.md` / `design.md`, templates and shared showcase components. For Asimov projects, read `skills/frontend-design/references/asimov-alignment.md` for source discovery and current workbench mapping.

Carry the review and a task-effort acceptance check in the existing design output: a concise in-chat record is sufficient for bounded work; architectural work carries it into the spec and plan. Clear `GO_FOR_UI` before detailed visual design; resolve `REVISE_IA` from available evidence and authority. The policy's narrow `NOT_APPLICABLE` exception covers IA-preserving corrections, not “small” task-flow changes. This adds no approval turn and does not invoke an implementation skill during architectural brainstorming.

## Architecture Delta Probe

For architecture-affecting work in an existing project, read and apply `docs/architecture-delta-principle.md` before exploring implementation approaches. The probe is the design workflow's current-state admissibility check, not a separate architecture mode or human approval ceremony.

1. State the desired outcome and required architectural properties independently of a preferred implementation.
2. Reconstruct the smallest relevant observed architecture from current code, tests, contracts/configuration, accepted architecture records, and runtime evidence where material.
3. Classify every required property as `SATISFIED`, `PARTIAL`, `UNSATISFIED`, `UNKNOWN`, or `CONFLICTING`.
4. Only `PARTIAL` and `UNSATISFIED` may create architecture delta items. `UNKNOWN` requires targeted investigation; it is not evidence that a capability is missing. Resolve conflicting or stale evidence before designing around it.
5. If the verified delta is empty, stop architecture change with `NO_CHANGE_REQUIRED`; documentation alignment may still be appropriate, but do not manufacture implementation work.
6. For a non-empty delta, keep every proposed change inside that verified delta, identify what existing owners/boundaries must not change, and define observable closing evidence before implementation planning.

Use the current Working Context and repository evidence rather than creating a new durable architecture ledger or requiring a whole-repository scan. A greenfield project may have an empty observed implementation, but still separate required properties from technology preferences and check for reusable platform/repository capabilities first.

## Build vs Reuse vs Adopt Is a Design Decision

For any meaningful capability introduced or materially changed, brainstorming MUST explicitly consider whether to:

1. **Not build it at all** — remove the need through scope reduction or YAGNI.
2. **Reuse existing code in the repository** — prefer an already-correct local implementation over duplication.
3. **Use the language standard library or native platform feature** — prefer built-in capabilities when they satisfy the requirement.
4. **Use an already-installed dependency** — prefer an existing dependency when its current contract fits.
5. **Adopt a new open-source dependency** — consider mature external packages before writing custom infrastructure.
6. **Build custom code** — only when the earlier options do not satisfy the feature's requirements or create worse constraints than they remove.

This is inspired by the Ponytail "stop at the first rung that holds" approach, but Livingware applies it during design rather than waiting until implementation. The goal is not dependency maximization; it is minimizing unnecessary code and maintenance while preserving the feature's MVL, architecture, trust boundaries, and long-term operability.

### Required Dependency Discussion

When an approach introduces a capability that could plausibly be supplied by open source, the design discussion must compare **build vs adopt** before the user approves the approach. Cover the dimensions that materially affect the decision:

- fit to the smallest real user journey / MVL
- existing in-repo capability or overlap
- API/behavioral fit and amount of adapter code required
- maturity, maintenance activity, release stability, and ecosystem adoption
- license compatibility
- security / supply-chain implications
- dependency size and transitive dependency burden
- runtime/platform compatibility
- performance and operational characteristics relevant to the feature
- upgrade/migration cost and lock-in
- whether the package owns a boundary Livingware should keep under local control
- whether adopting it removes more code/complexity than it introduces
- whether a narrow spike is needed to prove the package before committing the architecture

Do not choose "build" merely because custom code is possible. Do not choose "adopt" merely because a package exists.

For important or unfamiliar dependencies, research current package/repository health during brainstorming. Treat package selection as architecture evidence, not an implementation afterthought.

### Dependency Decision Output

The approved design should make the decision visible. Use a concise record such as:

```text
Capability: <what the feature needs>
Decision: reuse | stdlib/native | existing dependency | adopt OSS | custom build
Candidate(s): <package/project or existing module>
Why: <fit to MVL and architecture>
Rejected alternatives: <brief reasons>
Risks/constraints: <license/security/lock-in/runtime/etc.>
Plan prerequisite: install + smoke/contract verification required? yes/no
```

If a new dependency is selected, the later implementation plan must include declaration/pinning, installation, compatibility verification, and a real smoke/contract test before downstream feature code depends on it.

## Approval Is About Scope, Not Ceremony

Small does not mean risk-free: a one-line permission or deletion change can require approval. Conversely, repeating approval for a fully specified, reversible change adds no new decision. Ask about the unresolved choice or expanded risk, not merely whether to continue.

Do not treat approval of a spike as permission to ship it. Compare reuse/native/dependency options before adding meaningful capability; capability to build or the existence of a package does not establish fit.

## Checklist

- **Feasibility probe:** define the question, use an authorized bounded probe, and report the result and its limits. A disposable probe grants no authority to ship.
- **Bounded change:** use the nearest contract and implementation, resolve material ambiguity from evidence, and proceed under existing authority. Record a short approach only when useful.
- **Architecture:** establish the actual delta, investigate unresolved properties, and preserve the existing decision when its properties still hold. Compare only viable alternatives. Record the selected design and affected verification in the owning specification. Obtain a decision only for an unresolved material choice or genuine boundary.
- **Transition:** after design is settled, use the next workflow that fits the remaining work. Use a plan when real dependencies or acceptance gates need coordination. Continue an existing active plan when it already owns the work.

## The Process

The subsections below serve the bounded and architectural paths (a spike stops at a scoped investigation and recommendation). Sections from **Exploring approaches** onward are architectural-path depth — for bounded work, inspect the context and ask only about decisions that remain materially unresolved.

**Understanding the idea:**

- Check out the current project state first (files, docs, recent commits)
- Before asking detailed questions, assess scope: if the request describes multiple independent subsystems, flag this immediately. Don't spend questions refining details of a project that needs to be decomposed first.
- If the project is too large for a single spec, help the user decompose into sub-projects: what are the independent pieces, how do they relate, what order should they be built? Then brainstorm the first sub-project through the normal design flow. Each sub-project gets its own spec → plan → implementation cycle.
- Ask only about material unresolved choices. Group independent questions that need the same decision-maker and wait only for answers that block dependent work.
- Focus on understanding: purpose, constraints, success criteria
- For architecture-affecting work, distinguish required architectural properties from the user's or agent's initially proposed mechanism before calculating the delta
- Identify meaningful capabilities that could be reused or supplied by existing/open-source dependencies before locking architecture around custom implementations

**Exploring approaches:**

- Do not explore implementation approaches for architecture-affecting work until a non-empty Architecture Delta has been established
- Compare the viable approaches when the decision has material trade-offs
- Include the build/reuse/adopt strategy when it materially differs between approaches
- Present options conversationally with your recommendation and reasoning
- Lead with your recommended option and explain why
- YAGNI ruthlessly - remove unnecessary features from every approach and design
- Prefer the earliest rung that fully satisfies the requirement without violating security, accessibility, data-loss protection, governance, or required architectural boundaries

**Presenting the design:**

- Once you believe you understand what you're building, present the design
- Scale each section to its complexity: a few sentences if straightforward, up to 200-300 words if nuanced
- Ask about unresolved material choices; do not require a separate approval for each explanatory section
- Cover: architecture, components, data flow, dependency strategy, error handling, testing
- Make the observed architecture, verified delta, scope fence, and delta-closing evidence visible for architecture-affecting work
- Make new dependency choices and their verification prerequisites explicit
- Be ready to go back and clarify if something doesn't make sense

**Design for isolation and clarity:**

- Break the system into smaller units that each have one clear purpose, communicate through well-defined interfaces, and can be understood and tested independently
- For each unit, you should be able to answer: what does it do, how do you use it, and what does it depend on?
- Can someone understand what a unit does without reading its internals? Can you change the internals without breaking consumers? If not, the boundaries need work.
- Smaller, well-bounded units are also easier for you to work with - you reason better about code you can hold in context at once, and your edits are more reliable when files are focused. When a file grows large, that's often a signal that it's doing too much.
- Keep locally owned code at boundaries that encode product semantics, authority, governance, or irreversibility even when an open-source package handles lower-level mechanics.

**Working in existing codebases:**

- Explore the current structure before proposing changes. Follow existing patterns.
- Search for existing implementations and installed dependencies before proposing new code or new packages.
- Classify required architecture properties against current evidence; do not convert `UNKNOWN` into `UNSATISFIED`, and stop architecture work when the verified delta is empty.
- Where existing code has problems that affect the verified delta, include targeted improvements as part of the design.
- Don't propose unrelated refactoring. Stay focused on what serves the current goal and verified delta.

## After the Design (architectural path)

**Documentation:**

- Update the existing design owner when a durable specification is required. Use the repository's chosen location for new specifications.
- Record the Architecture Delta Review, including evidence basis, observed architecture, required properties, verified delta, scope fence, closing evidence, and disposition
- Record material build/reuse/adopt decisions and selected dependency candidates in the design
- Commit the specification only when the current scope and repository workflow authorize a commit.

**Spec Self-Review:**
After writing the spec document, look at it with fresh eyes:

1. **Placeholder scan:** Any "TBD", "TODO", incomplete sections, or vague requirements? Fix them.
2. **Internal consistency:** Do any sections contradict each other? Does the architecture match the feature descriptions?
3. **Scope check:** Is this focused enough for a single implementation plan, or does it need decomposition?
4. **Ambiguity check:** Could any requirement be interpreted two different ways? If so, pick one and make it explicit.
5. **Architecture Delta check:** Does every architecture-changing proposal trace to a `PARTIAL` or `UNSATISFIED` required property backed by current evidence? Are `UNKNOWN` items investigations rather than changes, is the scope fenced, and would an empty delta have stopped the design?
6. **UI design check:** When UI is involved, does the design carry the JTBD, cognitive-work allocation, IA disposition, exact design-source/template/component mapping and a task-effort check? Does it resolve material source drift without claiming unmeasured human benefit?
7. **Dependency decision check:** Does every meaningful new capability have a resolved build/reuse/adopt decision? If a new package is chosen, are rationale, constraints, version/pinning intent, and required smoke/contract verification clear enough for writing-plans?

Fix any issues inline. No need to re-review — just fix and move on.

**Decision continuity:**

The written spec must preserve the approved design. Ask for approval when it introduces a material scope, authority, dependency, or design change; otherwise reference the existing decision and continue the authorized work. Preserve project-required UX acceptance and independent assurance.

**Implementation:**

- Use [writing-plans](../../writing-plans/SKILL.md) when a new executable plan is needed. Carry the accepted delta, dependency choices and acceptance evidence into the current owner.
- Use an existing plan or proceed with a bounded implementation when the remaining work already fits either path.

## Visual Companion

Use a visual when a concrete layout, diagram or comparison improves the decision. Prefer the existing authorized presentation surface. If opening a separate browser or starting a service needs user action or consent, offer it with the relevant question and continue independent work during the wait. Follow the [visual companion guide](../visual-companion.md) when using that tool. Project requirements for an interactive UX decision and actual renderer still apply.
