# Livingware Skill Runtime Architecture

**Status:** accepted implementation basis  
**Date:** 2026-09-16


Execution authority follows [single accountable execution](mvl-laws.md#single-accountable-execution). Host tool availability does not confer authority to dispatch another agent.

## Purpose

Livingware Engineer treats a skill as a discoverable entry into a reusable, context-conditioned workflow rather than as a monolithic prompt bundle. Stable executable behavior belongs in tools/operators; stable cross-cutting constraints belong in policy; reusable state transitions belong in workflows; context-dependent choice belongs in routing. Evaluation and learning are attributed to the layer that owns the failure and proceed at different cadences.

This architecture preserves native harness skill discovery, progressive disclosure, token-economics discipline, and explicit human authorization for generalized behavioral learning. It does not introduce a mandatory meta-router, a new orchestration runtime, or an autonomous self-improvement loop.

## Epistemic complementarity and instrumental determinism (2026-12-03)

Induction (generalizing from evidence), deduction (deriving consequences from premises), and abduction (forming explanatory hypotheses) are complementary reasoning methods. Do not equate formal deduction with a fixed task workflow, or treat model learning as a reason to abandon reliable harness-side deductive computation.

Determinism is a means, not an end: use deterministic code to preserve genuine system invariants and stability and reduce the total lifecycle cost of well-defined repeatable operations. Reuse mature, applicable procedures and existing executable knowledge from the outset as priors to reduce unnecessary exploration, early operational volatility, and cost. Distinguish adaptable procedural defaults from mandatory policy, and both from exact computational contracts. A mature procedure need not be binding; a deterministic implementation need not be correct.

Select the least sufficient mix of reusable procedures, operators and adaptive reasoning by demonstrated or well-founded value, applicability, model capability, repetition, consequence, engineering and maintenance cost, and lost flexibility. Do not require agent rediscovery of already solved problems, promote every procedure into code, or prescribe a cognitive path solely for predictability. Keep binding correctness, authority, safety and integrity controls. Revisit scaffolding when evidence changes its value; no new gate, mandatory learning run or verification ceremony follows from this principle. The existing [knowledge application guidance](../skills/knowledge-engineering/references/application.md) owns operation-level decomposition and selective formalization.

### Validated computation and selective reliability engineering (2026-12-03)

The tool/operator layer inherits mature computational knowledge and accumulated applicable assurance; a task-generated deterministic script is not automatically an equivalent engineered capability. Generation provenance, exact execution, reusable asset status, correctness and operational maturity are independent. Reuse suitable mature implementations and evidence, synthesize task-specific computation where needed, and selectively retain or engineer assets when justified by continuity, lifecycle value or binding requirements. Execution assurance follows consequence independently of reuse, including one-off high-impact work.

The existing [computational asset triage](../skills/knowledge-engineering/references/application.md#computational-asset-triage) owns this selection; existing software-engineering owners perform proportionate reliability work. Object-level asset changes and policy-level learning about triage have different evaluation claims and cadences. Apply MVL / Minimum Sufficient Change; no new workflow layer, mandatory pipeline, approval gate, autonomous learning run or exhaustive testing requirement.

## Historical lineage

The design deliberately echoes workflow management and process mining:

```text
workflow/BPM
  -> process as executable structure
process mining
  -> actual execution as observable traces
adaptive process management
  -> observed behavior informs future process design
agentic workflows
  -> model selects actions dynamically
Livingware
  -> dynamic routing + invariant operators + layer-specific eval/learning
```

The inherited principle is that the path through a system is itself an observable object. The difference is that an agentic system contains software intelligence between activity nodes, so "the process" must be decomposed into distinct owners rather than represented as one fixed process model.

## Canonical layers

### Tool / Operator

An operator is invariant executable capability. Its semantics should be deterministic or mechanically testable enough that repeated natural-language interpretation is unnecessary.

Examples include repository inspection primitives, version synchronization, a polluter-finding script, a schema validator, or a token-usage analyzer.

The authoritative owner is executable code plus focused tests. A workflow decides when to invoke an operator; it does not restate how the operator works.

Do not create scripts merely for architectural symmetry. Promote behavior into an operator only when it is reusable and mechanical and the executable form is cheaper or more reliable than repeated agent interpretation.

### Policy / Invariant

Policy contains stable constraints that remain true across workflows and cannot simply become executable operators: authority, destructive-operation boundaries, architecture laws, evidence requirements, and similar cross-cutting rules.

Policy constrains routing, workflows, and operators but does not perform ordinary task routing. Keep one authoritative owner and point to it rather than duplicating the rule across skills.

### Workflow

A workflow is reusable state-transition structure. It defines admissible states, transition conditions, evidence required to leave a state, recovery paths, and exit/handoff conditions.

A workflow should express structure such as:

```text
observation
  -> localize uncertainty
  -> choose next distinguishing action
  -> observe result
  -> route again
  -> exit or recover
```

It should not encode every possible command, platform mechanic, or tool implementation.

#### Requirements continuity across workflows

Any workflow that elicits, clarifies, reconciles or materially changes requirements applies the [shared requirements workflow contract](../skills/requirements-clarification/references/requirements-workflow.md). It owns source preservation, scoped consistency and disposition semantics plus the conditional task-continuity contract. The discoverable `requirements-clarification` skill is an entry for that unresolved state; domain and software-design workflows remain separate owners. Durable application state stays with the existing runtime/task/artifact owner, not with the skill, transcript or a parallel ledger. A lightweight file-based workflow may use its existing authoritative versioned artifact; this policy adds no mandatory database or meta-router.

#### Knowledge-engineering composition

[Knowledge Engineering](../skills/knowledge-engineering/SKILL.md) is the umbrella discipline for reusable knowledge assets. Knowledge Formation is a first-class subdomain, with discovery, representation, selective formalization, application and evolution as complementary, revisitable concerns. This is a methodology taxonomy, not an epistemic, authority or runtime-layer classification. Specialist capabilities compose to cover the declared task, with one authoritative owner for each decision or artifact. Research uncertainty, requirements, evaluator design/qualification and software implementation stay with their existing workflows. Route at the actual unresolved state and hand back the relevant evidence; do not add duplicate gates, parallel owners or a new orchestration layer. This does not redefine existing research uncertainty decomposition or any domain authority model.

### Router

Routing is dynamic, context-conditioned choice. Native harness matching owns first-hop skill discovery where the harness already supports it. After entry, routing is recurrent: every meaningful observation can change the next workflow state, operator, reference, or exit decision.

```text
current state + current evidence
        -> route
        -> operator/reference/transition
        -> observation
        -> route again
```

A host with native skill matching must not be wrapped in a second mandatory meta-router merely to reproduce discovery capability.

#### Conceptual-to-engineering reclassification invariant

Routing remains recurrent across the life of a conversation, not only at the first user turn. When a conceptual or research discussion begins proposing a named contract, interface, service, store, object, or subsystem for a real software project, the current state has changed from conceptual exploration to engineering design. Native skill matching should expose the matching design workflow at that point, and that workflow must inspect the existing project/repository before proposing an architectural delta.

This transition must not require an always-on meta-router. The discoverable design skill description is responsible for matching the new current state; purely conceptual research with no project design decision remains outside the engineering-design workflow.

### Skill

A skill is the user-facing discovery and workflow-entry package. A root `SKILL.md` normally owns only:

- a discriminating activation description;
- the entry/exit lifecycle needed whenever selected;
- hard local invariants that must remain visible;
- the smallest sufficient workflow contract; and
- progressive-disclosure pointers to workflow/reference/operator owners.

Reference knowledge remains reference knowledge. Deterministic mechanics remain executable owners. A skill does not become authoritative merely because it mentions them.

### Maintaining and publishing shared skills

Use the host's native authoring and discovery tools, such as Hermes `skill_manage`, for ordinary creation, targeted patches, reference maintenance and lint where available. Use the authoritative repository workflow for repo-owned skills; a local skill write, lint result or background learning suggestion does not publish or authorize a shared change. Do not load a separate skill creator to repeat these mechanics.

Before publishing, verify the discovery trigger against the nearest competing state, preserve one owner per policy and tool, and keep detailed guidance conditional. For repo instructions, keep stable invariants and short pointers in `AGENTS.md`; move procedures only when the new owner actually covers the old behavior and exceptions. Check changed references, static contracts, package contents and native discovery. Use [skill review](../skills/skill-review/SKILL.md) only for a material review; generalized behavioral evaluation is separate, explicitly authorized work, not a publication default.

## Placement rule

When adding or moving guidance, decide ownership in this order:

```text
Can the behavior be enforced deterministically and reused?
  YES -> tool/script/test
  NO  -> does it constrain most executions regardless of context?
          YES -> policy/invariant
          NO  -> is it reusable transition/recovery structure?
                  YES -> workflow
                  NO  -> dynamic routing or conditional reference
```

## Execution trace model

Livingware does not require a new persistent trace database, but evaluation should reason about executions using a common conceptual shape:

```text
Episode
  task/context basis
  -> state_0
  -> routing decision_0
  -> operator/reference/transition_0
  -> observation_0
  -> state_1
  -> ...
  -> exit/outcome
```

When available, an evaluation should preserve or reconstruct enough identity to compare alternatives: task/fixture identity, relevant repository state, model/harness version, selected skill/workflow version, operator versions, routing decision point, observations, outcome, latency, token counts, and tool-call counts.

This is an evaluation model, not a requirement to create a new always-on telemetry ledger.

## Failure attribution

Classify the observed problem before changing the framework:

```text
Observed failure
  +-- IMPLEMENTATION -> product/code owner
  +-- ENVIRONMENT    -> fixture/runtime/config owner
  +-- CAPABILITY     -> tool/operator owner
  +-- STEERING
        +-- ROUTING  -> selection/branch/stop owner
        +-- WORKFLOW -> topology/transition/recovery owner
        +-- POLICY   -> cross-cutting invariant owner
```

Rules:

- a routing failure does not authorize a tool change;
- a correct tool should not be mutated because the router chose it badly;
- a workflow loop is not repaired by making skill activation broader;
- a local inconvenience does not justify a policy change;
- a confirmed deterministic operator bug is fixed immediately through its regression contract;
- generalized steering changes remain subject to the behavioral-learning admission rules.

> **Learning authority follows failure attribution. Change the smallest owning layer that explains the evidence.**

## Four evaluation and learning cadences

Cadence describes how readily a layer may be evaluated and revised when evidence exists. It does not create a schedule or autonomous mutation loop.

### Routing clock — fast

Evaluate selection, false/missed activation, collision, branch choice, stop choice, unnecessary tool-family activation, latency, and token cost. Cheap targeted routing evals are appropriate whenever routing behavior materially changes.

### Workflow clock — medium

Evaluate transition quality, convergence, recovery, looping, handoff, and capability-floor preservation. Generalized topology changes require repeated materially independent steering evidence or an explicit architecture change.

### Tool clock — slow semantic evolution; immediate correctness repair

Evaluate contract correctness, determinism, compatibility, failure handling, output bounds, and performance. New semantics or expanded capability are versioned and deliberately admitted. A proven correctness defect does not wait for the slower learning cadence.

### Policy clock — slowest

Evaluate invariant preservation, bypass resistance, authority/admissibility consequences, and cross-workflow effects. Policy changes require explicit architecture/governance reasoning because their impact radius is broad.

```text
routing adaptation frequency
  > workflow evolution frequency
  > tool semantic evolution frequency
  > policy evolution frequency
```

## Counterfactual / what-if evaluation

Process simulation is useful because it asks not only "what happened?" but "what could have happened under a different process choice?" Livingware supports this as an evaluation technique while keeping synthetic evidence distinct from observed evidence.

### Evidence provenance

Every result used in a counterfactual comparison must be classifiable as one of:

- `OBSERVED` — produced by a real execution against the declared fixture/environment;
- `REPLAYED` — deterministically recomputed from frozen observed inputs and deterministic operators;
- `SIMULATED` — generated by an explicit transition/probability model;
- `INFERRED` — estimated by a model or analytical approximation rather than directly generated by the system under test;
- `ASSUMED` — supplied as a scenario parameter without empirical support in the current comparison basis.

Never relabel `REPLAYED`, `SIMULATED`, `INFERRED`, or `ASSUMED` output as an observed episode.

### Intervention contract

A counterfactual comparison must name:

```text
layer: ROUTING | WORKFLOW | TOOL | POLICY
decision_point: exact branch/state being changed
original_choice: actual or baseline choice
alternate_choice: candidate choice
frozen_basis:
  task/fixture identity
  repository/input state
  relevant workflow/policy versions
  operator versions
  model/harness/config pins where material
mode: REPLAY | MONTE_CARLO | REAL_REEXECUTION
seed: required for stochastic simulation
rollouts: required for Monte Carlo
metric_provenance: OBSERVED | REPLAYED | SIMULATED | INFERRED | ASSUMED
```

A comparison that changes multiple semantic layers simultaneously cannot claim attribution to one layer unless separate evidence isolates their effects.

### Supported modes

#### REPLAY

Use when the alternative path can be recomputed from a frozen basis and deterministic operator outputs. Replay is useful for path cost, deterministic contract behavior, and transition consistency. It is not new empirical generalization evidence.

#### REAL_REEXECUTION

Run the alternate route/workflow against the same bounded fixture or other deliberately comparable environment. This is an experiment, not simulation; its outputs are `OBSERVED`. It is the preferred way to validate a promising simulated alternative when practical.

#### MONTE_CARLO

Use seeded zero-dependency simulation when branch outcomes, latency, token cost, retries, or failures are represented by explicit empirical or assumed distributions. The simulator must preserve provenance for every distribution and report empirical-supported and assumption-driven metrics separately.

Monte Carlo can estimate sensitivity and rank candidate alternatives. It must not make causal claims merely because one simulated branch has a better expected value.

### Causal counterfactuals are not part of the current MVL

A statement such as "route B would have caused success for the same episode" requires explicit causal assumptions or a structural causal model. Ordinary LLM generation, replay, or Monte Carlo over correlations is insufficient. The current implementation may use the term **what-if simulation** or **counterfactual evaluation**, but it must not claim identified causal effects.

## Simulation admission boundary

Simulation narrows search; reality remains the judge.

```text
observed problem
  -> attributed layer
  -> candidate alternative
  -> replay / simulation for prioritization or falsification
  -> real bounded re-execution when practical
  -> matched behavioral eval
  -> materially independent observed eval for generalized learning
  -> human-authorized retain / reject
```

Simulation results may:

- expose impossible or dominated workflow alternatives;
- estimate token/latency/tool-call consequences;
- rank candidate routing/workflow changes;
- identify sensitivity to assumptions; and
- guide which real eval is worth paying for.

Simulation results may not by themselves:

- satisfy the materially independent empirical case required for generalized behavioral learning;
- authorize a policy or tool semantic mutation;
- turn prediction confidence into correctness or authority; or
- bypass normal verification of the real execution path.

## Token economics

The process path is part of cost. Evaluate at least:

```text
static context
+ selected workflow context
+ conditional references
+ tool schemas
+ tool request/response payloads
+ serial model turns
+ reasoning/output tokens
+ retries and reruns
```

For what-if simulation, also include simulation cost itself. Do not spend more tokens or runtime exploring counterfactuals than the uncertainty or prospective saving justifies. Prefer cheap replay first, then bounded Monte Carlo, then real re-execution for alternatives that remain plausible.

## Implementation invariants

1. Native harness matching remains first-hop discovery where available.
2. No mandatory meta-router is introduced.
3. No new durable learning/simulation database is introduced for this refactor.
4. Routing, workflow, tool, and policy evals remain separately attributable.
5. Simulation provenance is mechanically visible in test/eval output.
6. Simulation cannot count as independent observed evidence for generalized learning.
7. Behavioral learning remains explicitly human-initiated under the existing budgeted-learning contract.
8. Causal claims are forbidden unless a future design introduces and validates explicit causal identification semantics.
