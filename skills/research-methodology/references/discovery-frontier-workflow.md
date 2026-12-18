# Discovery frontier and mandatory pre-experiment gate (conditional detail)

This reference belongs to the `research-methodology` root. Load it when starting or materially revising a maintained research program, nominating a new candidate, or drafting/promoting an experiment. For an already active governed experiment with frozen owner/basis, use the plan, not a repeat of the authoring gate.

## Research Discovery Kanban

Represent research as a derived epistemic graph:

```text
Design Goal
    |
    v
Uncertainty frontier
    |
    +-- U1 CLOSED
    +-- U2 FALSIFIED / RETIRED
    +-- U3 OPEN  <- active frontier
    |      |
    |      v
    |   Experiment
    |      |
    |      v
    |   Evidence-bound result
    |      |
    |      +-- closes U3
    |      +-- narrows U3
    |      +-- exposes one child uncertainty
    |      `-- inconclusive / stop
    |
    `-- U4 BLOCKED_BY U3
```

This graph is **derived state**, not a second authority system. Requirements, architecture/specs, experiment contracts, datasets, code, and terminal evidence keep their existing authoritative owners. The discovery map links to them and projects current epistemic state.

## Required uncertainty-node contract

Each live uncertainty should be representable as:

```yaml
uncertainty_id: U<n>
design_goal: <goal id / statement>
question: <one falsifiable or discriminating question>
why_it_matters: <decision blocked by this uncertainty>
state: OPEN | ACTIVE | BLOCKED | CLOSED | FALSIFIED | RETIRED | UNRESOLVED

competing_explanations:
  - <H1>
  - <H2>
  - ...

already_ruled_out:
  - <hypothesis + exact evidence/scope>

strongest_evidence:
  - <artifact / receipt / source>

owner: <current research owner>
dependencies:
  - <upstream uncertainty ids>

next_discriminating_action:
  type: literature | analysis | probe | experiment | evaluation
  question: <what observation distinguishes explanations?>

outcomes:
  <outcome-A>: <concrete decision/action -> next state or STOP>
  <outcome-B>: <concrete decision/action -> next state or STOP>

closure_condition: <evidence required to close this node>
```

Do not create a durable artifact when an existing roadmap/ledger can carry these fields. A project may use Markdown, JSON, issue metadata, a graph database, or another representation; the methodology specifies the semantics, not a storage format.

## MICE-style uncertainty decomposition

Before designing experiments, decompose the explanation space so branches are:

- **Mutually independent/distinguishable enough for the current decision** — do not collapse data quality, routing, representation, scorer/interface behavior, model capability, and policy effects into one "model problem."
- **Collectively explanatory enough** — cover the material alternatives that would lead to different design decisions; do not demand metaphysical completeness.
- **Intervention-friendly** — prefer branches that can be distinguished by changing one causal variable or one justified interaction.
- **Evidence-convergent** — every branch has an observable result capable of eliminating, retaining, or narrowing it.

This is a research decomposition rule, not a requirement that real-world causes be perfectly independent.

## Existing-evidence-first law

When research occurs inside a project with maintained research state, project evidence is the starting point, not optional background.

Before external discovery, model/tool recommendation, candidate nomination, benchmark comparison, or a new experiment proposal:

1. resolve the current owning roadmap/spec or other explicit research owner;
2. inventory directly relevant terminal reports, sealed results, memos/guides, active/stopped/superseded experiments, already-tested candidates, and protected/unopened evidence;
3. bind reused evidence to its production context and classify reuse as `EXACT_REUSE | PARTIAL_REUSE | STALE`;
4. state what the internal evidence already supports, rules out, or leaves unresolved;
5. only then use external literature, benchmarks, repositories, model cards, leaderboards, or OpenResearch-style discovery to fill a named residual evidence gap, challenge a retained hypothesis, or nominate a genuinely non-duplicative candidate.

The governing order is:

```text
current owner + existing project evidence
  -> current uncertainty / evidence gap
  -> external research targeted at that gap
  -> bounded candidate or hypothesis
  -> smallest discriminating experiment, or STOP
```

This is **internal evidence first, evidence quality always**. Project evidence is not privileged merely because it is local: stale, incomparable, exposed, or contract-invalid evidence must be downgraded explicitly. External evidence does not reset a maintained research program to a blank slate.

Every newly proposed candidate must state:

- **evidence gap addressed** — what material uncertainty remains after considering existing evidence;
- **non-duplication delta** — what this candidate can establish that current evidence/candidates cannot;
- **expected information gain** — what concrete decision/action the evidence could improve relative to acting now, and why the gain justifies its cost.

Novelty, popularity, leaderboard position, availability, or a new paper/repository is not by itself a valid research delta.

### Existing-dependency-first capability review

For research whose decision concerns a software capability, dependency adoption, replacement, or integration, extend the existing-evidence-first census to the incumbent implementation and directly relevant existing dependencies **before surveying alternative implementations**. This is a targeted extension of the current census, not a new gate or separate research artifact. Scientific questions unrelated to dependency selection need not perform this review.

- Inspect the actual pinned revision and local/fork changes, then relevant upstream main/release changes and merged/open pull requests. Compare claim-bearing code, interfaces, tests and known limits; an open PR is a candidate, not delivered capability. Do not infer absence from a missing search result.
- Compare each decision-relevant candidate capability with existing local code and dependency implementations. Distinguish unavailable capability, SDK availability, actual application integration, verified real-path operation, and continuous lifecycle support where relevant (e.g., incremental update, invalidation, quality feedback). Source presence is not runtime completion; only claim the level supported by evidence. Do not integrate unused SDK features merely to increase coverage.
- Classify the residual delta as already implemented, available upstream, pending upstream, partial integration or capability gap, genuinely new, incompatible, previously rejected, or unverified. Prefer existing native code or a supported upgrade, then the smallest necessary adapter; consider external alternatives only for a named residual need or credible competing mechanism with positive decision value.
- Preserve established domain invariants, identities, authority and evidence/replay contracts. A generic dependency's data model or identifier is not automatically valid in a particular domain. Compare observable properties, not matching names; retain one authoritative owner and avoid parallel models, pipelines, evaluators or stores.
- Evaluate one-time and recurring integration, upstream maintenance and verification costs under the existing [Development and Verification Economy](../../../docs/architecture-delta-principle.md#development-and-verification-economy). Identify obsolete local code/tests that can be retired after a verified replacement; upstream contribution may be preferable for reusable fixes. Do not upgrade, merge PRs, or start implementation merely because a candidate is identified.

Record only decision-relevant source/revision references, actual call-path evidence, residual gap, and reuse/upgrade/integrate/retain/STOP disposition in the existing owner. When the incumbent or an upstream candidate already offers a sufficient path, stop the broader alternative survey unless new evidence could change the decision. Route a known integration defect with a sufficient remedy to ordinary engineering; reserve experiments for genuinely unresolved comparisons. No mandatory maturity matrix, exhaustive PR census, new benchmark, or additional approval gate.

### Decision sensitivity across the research program

Before nominating a successor, synthesize the directly relevant closed, negative, inconclusive and active evidence across the existing research owner, not just the latest experiment. Distinguish a remaining scientific uncertainty from an unsettled decision. Ask which concrete product, architecture, scientific or engineering decision a credible positive, negative or inconclusive outcome would change, and what additional decision value remains after prior results. If all credible outcomes lead to the same current decision, STOP, preserve the residual uncertainty and state evidence-triggered reopening conditions. A locally new hypothesis can still be redundant at the program level.

If the decision can change, compare the smallest sufficient evidence action with its marginal cost (time, tokens, supplier cost, review and maintenance); prefer retained evidence or a targeted deterministic check when sufficient. A concrete, attributable engineering defect with a sufficient correction belongs to the existing engineering owner, not a new scientific experiment. Fundamental or exploratory research can name a scientific decision or knowledge contribution tied to an established scientific goal; explain what the evidence would establish and why that contribution warrants the cost. A residual knowledge gap alone is insufficient; no immediate commercial outcome is required. Record the judgment briefly in the existing owner/frontier. No new approval gate, numeric value-of-information score, separate report or mandatory repeated census.

## External grounding before original research

At a new or materially changed research question, after resolving the existing owner and evidence gap, perform a targeted search of publicly accessible primary papers and relevant GitHub/open-source implementations before designing an original experiment. Include engineering practice notes, replication studies, negative results, and known failure boundaries when informative. A new project without maintained evidence starts from its design goal and uncertainty; do not invent an internal research history.

Compare the strongest relevant methods and actual implementations against the proposed claim, experimental conditions, and available native capabilities. Identify what is already established, what can be directly reused, what is only analogous, and what remains worth measuring. Read claim-bearing text and inspect actual code when implementation reuse or behavior is asserted; distinguish availability from verified execution. An external result may be sufficient to choose STOP without a new experiment. Do not run a broad systematic review by default, require a particular provider, or repeat the intake for an unchanged frozen experiment. If relevant search access is unavailable, or no comparable evidence is found, record that limitation rather than infer novelty. Retain only decision-relevant citations, code identities, and claim boundaries in the existing owner under the retention rule below.

### Literature intake qualification

When an external paper is being considered for a maintained research program, do not equate topical relevance with research value. First qualify whether the paper can create a defensible change in the current research state: challenge or support an active hypothesis, introduce a materially new mechanism, change an experiment or gate, supply missing evidence, or alter the next research action. Use `literature-qualification.md` for the bounded `ResearchCatalystAssessment` contract and depth-of-reading policy. Use `scholar-catalyst-benchmark.md` only when evaluating or benchmarking this qualification behavior against ScholarCatalyst-style positive versus topical-hard-negative cases.

**Durable external-evidence retention is mandatory when literature changes project research state.** When external literature materially supports or changes a project hypothesis, taxonomy, roadmap claim, design/architecture rationale, or adopted principle, retain that evidence in the owning research memo/guide in the same research change. Record a stable bibliographic citation (at minimum author/title/year plus DOI or another durable source identifier when available), the exact premise the source supports, and explicit limits/non-claims. The owning roadmap, ADR, or equivalent decision record MUST link to that evidence owner; evidence must not exist only in chat, transient search results, or model memory. Keep `external evidence != project synthesis != validated hypothesis != adopted design/architecture law != authority transition`. Decision records should reference the evidence owner and state only the implications actually adopted rather than duplicating a literature review.

### Model-training intervention qualification

When parameter learning is being considered, do not infer `training required` from an observed model error or benchmark gap. First separate reference/evaluator validity, deterministic computability, representation/context sufficiency, readout/interface/numerical integrity, existing-system sufficiency, calibration, residual attribution, and training admissibility. Use `model-training-qualification.md` to choose the smallest non-training repair, bounded training candidate, learning-system candidate, or evidence-supported STOP, and to contract any eligible training design to a Residual Experimental Frontier before automated search.

### Harness, weight, and search intervention placement

When agent improvement could change evidence/context, execution scaffolding, weights, or exploration diversity, use `intervention-placement-and-search.md`. Diagnose evidence sufficiency, execution integrity, and residual content quality before choosing a lever; first failure signals and aggregate plateaus are not causal attribution. Use harness-by-weights cross-evaluation when claiming transfer into parameters. Keep fresh-context branching optional and budgeted within one owned experiment; do not enable automatic fan-out or a default Fork-and-Flush schedule without local evidence and existing authorization.

## Unified experiment execution

When an eligible action invokes training, inference, rollouts, evaluation, or sandbox execution, use `research-services.md` for a provider-independent service contract, scoped permissions, shared budget accounting, code-mediated result reduction, evidence visibility, and optional RSI-Index reporting. Reuse host adapters and existing experiment records; load only the capabilities and schemas required by the current action.

The skill selects and interprets the experiment; the host execution boundary enforces each call. A documented interface does not prove service availability, budget enforcement, complete evidence inspection, or resumable approval. Improved scores remain evidence, not admission or activation authority.

## Start-of-thread protocol

Before opening a new research thread or experiment:

1. Resolve the current design goal and current research owner from the nearest authoritative roadmap/spec.
2. Load the current discovery context:
   - closed uncertainties;
   - falsified/retired hypotheses;
   - active/open uncertainties;
   - blocked downstream questions;
   - protected/unopened evidence;
   - active experiments and owners;
   - directly relevant terminal/sealed evidence and already-tested candidates.
3. Complete the existing-evidence-first census before substantive external discovery.
4. Identify exactly one primary uncertainty this thread addresses.
5. Search for existing current, archived, or parallel work that already owns or resolved it.
6. Bind reused evidence to its production context. Classify reuse as `EXACT_REUSE | PARTIAL_REUSE | STALE` when contracts changed.
7. For every new candidate, state the evidence gap addressed, non-duplication delta, and expected information gain.
8. If no credible outcome offers positive marginal decision or scientific value, stop instead of reopening work.

A new conversation is not a new research program. Cross-thread state belongs to the shared discovery graph.

## Mandatory pre-experiment context gate

Before drafting, creating, promoting, or authorizing any new research or experiment plan, verify the current maintained research state. Reuse already-inspected inputs whose version, scope and evidence pins still match. Reload inputs only when changed, unbound, missing or conflicting.

The gate MUST establish current applicability for:

1. the current owning roadmap/spec or other explicit research owner;
2. the latest directly relevant research memo or guide that may have changed the framing;
3. the latest terminal reports and sealed results that could change the active frontier;
4. the already-tested candidate/model/tool census, including negative and superseded results;
5. the currently active uncertainty node, including its competing explanations, dependencies, and closure condition.

Then restate the smallest sufficient context before plan drafting:

```text
Pre-experiment context gate:
Owner:
Roadmap:
Latest memo / guide:
Terminal / sealed evidence:
Tested candidates:
Reuse classification:
Active uncertainty:
Already closed / ruled out:
Single next discriminating action:
Possible outcomes -> concrete decision/action -> next state or STOP:
Gate: PRE_EXPERIMENT_CONTEXT_GREEN | PRE_EXPERIMENT_CONTEXT_NOT_READY
```

`PRE_EXPERIMENT_CONTEXT_GREEN` is valid only when the owner, roadmap, memo/guide, terminal evidence, tested-candidate census, reuse classifications, and active uncertainty are mutually consistent enough to identify exactly one next discriminating action or STOP.

If any required context is missing, stale, ambiguous, contradictory, or cannot be bound to its production context, the gate is `PRE_EXPERIMENT_CONTEXT_NOT_READY`. In that state:

- do not draft a new experiment plan;
- do not promote an existing draft as the next experiment;
- do not let the downstream plan itself substitute for the missing research context;
- repair the maintained roadmap/memo/discovery state first.

A new conversation, a recently written plan, or an already-loaded skill does not waive the context gate. The purpose of the gate is to prevent a locally coherent plan from drifting away from the maintained research program after new evidence changes the frontier.

### Demand-triggered research

A promising technology is not a prioritized product research project. Wait for a concrete workload, quality or assurance requirement, incumbent insufficiency, or measured lifecycle-cost gap. Keep OBSERVE entries unprioritized within the existing owner, without allocating an executor, dependencies, benchmark or budget. Revisit through existing product feedback, architecture review or research intake. Where native reuse or ordinary engineering is sufficient, stop; only residual decision-relevant uncertainty enters prioritized backlog. Preserve active authorizations and qualified evidence. Fundamental research explicitly authorized by its owner remains eligible when it has positive decision sensitivity.
