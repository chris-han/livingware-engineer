# Knowledge formation and representation

Use when deciding what knowledge to form or how to represent/formalize it. Work from the intended reusable output, not from a preferred graph, language or engine.

## Discover knowledge requirements

Establish the competency questions: what should the knowledge enable its consumer to understand, explain, decide, predict or do? Identify source scope, intended use, existing assets, authoritative owners and the cost of a material omission. Discovery is not limited to literature: use authorized domain documents, expert decision episodes, actual practice, disagreement, counterexamples and user feedback. When intent is unclear, use the shared requirements workflow; when a scientific uncertainty requires investigation, use research-methodology. Neither is an automatic prerequisite to forming knowledge from sufficient sources.

For tacit knowledge, ask about a concrete decision episode: cues noticed, alternatives considered, conditions changing the choice, exceptions, unavailable evidence, and how the expert knew. Separate observed behavior from the expert's explanation, analyst reconstruction and accepted rule. Do not generalize a single success or preference into universal knowledge.

## Form before compressing

Preserve the source material, native locators, provenance, version/effectivity and declared scope. Reuse existing normalization and source-resolution owners. Discover the actual concepts, relations, constraints, conditions, exceptions, dependencies and conflicting interpretations required by the competency question. Combine exact extraction for mechanically identifiable fields with interpreted extraction for meaning when appropriate.

Evaluate whether the evidence supports the entire proposition, not merely whether its quoted words occur. Preserve unresolved coverage, semantic attachment, modality, temporal scope and contradictions. A summary, retrieval snippet, extracted graph edge or model proposal is not a substitute for the source. When source scope is incomplete, make the missing dependency explicit and repair only if it can materially improve the deliverable.

## Triage along independent dimensions

These dimensions are mutually inclusive descriptions of one knowledge asset, not alternative lifecycle states.

| Dimension | Question |
| --- | --- |
| Epistemic role | Is it a source, observation/evidence, assertion, accepted knowledge, hypothesis, model, experience, procedure, norm or derived result? Use the host's established taxonomy. |
| Semantic meaning and maturity | What is asserted, under what conditions, with what unresolved parts? Can the meaning be stabilized without distortion? |
| Authority | Who may endorse the assertion, procedure or norm and for what scope? What binding source or acceptance process applies? |
| Representation | What form preserves the material meaning and supports the competency question with least complexity? |
| Formalizability | Which operations are exact, interpreted within a bounded frontier, or still require open discovery? |
| Evaluation | What evidence would establish source fidelity, coverage, representational adequacy and suitability for use? |

Do not invent a universal authority hierarchy. Do not infer authority from storage location, serialization, validation status, or repeated use. One object may support several views; keep the authoritative semantic identity and derived views distinct.

## Minimum sufficient representation

Prefer the simplest existing form that answers the competency question with adequate fidelity. Typical outcomes (not exclusive classes and not a promotion ladder):

- Source-linked documents or descriptive assertions for explanation, research synthesis and reference knowledge.
- Typed facts and structured knowledge objects for exact retrieval, comparison and aggregation.
- Semantic model/ontology for definitions, shared concepts, relations and constraints. Add graph representation only when a named relationship-dependent computation or user need warrants it; the graph itself grants no authority.
- Dynamic/causal/transition models for time-dependent behavior or interventions; use system-dynamics-modeling if that is the actual need, and distinguish hypotheses/simulations from observations.
- Procedural guidance or Skills for repeatable context-conditioned work; apply the [shared skill publication contract](../../../docs/skill-runtime-architecture.md#maintaining-and-publishing-shared-skills), not a new prompt for every principle.
- Typed semantic predicates and decision contracts when material conditions and outcomes can be specified.
- Compiled rules when the existing execution and governance contract warrants a formal decision artifact.

A stable label, prose guideline, template or JSON output is not proof that its meaning is formalizable. Use [application](application.md) to assess the computational split during formation as well as at use time. Preserve creative or open-textured heuristics without forced formalization. Record the reason to formalize, not just the ability to do it.

## Handoff and exit

Return the intended asset with its semantic basis, evidence references, actual authority/admission status, chosen representation and material limits; reuse the existing asset owner. If a system design delta is necessary, hand the agreed knowledge semantics and operation requirements to brainstorming. If a quality claim requires an instrument or research question, route to its existing owner. If the descriptive artifact is sufficient, stop without constructing an executable rule or benchmarking unrelated models.
