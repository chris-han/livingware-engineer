# Knowledge application and selective formalization

Use at formation time when deciding whether knowledge should be formalized and at application time when deciding how to use it. A mechanism is selected per operation, not per document, domain, skill or model size.

## Decompose and triage

Separate evidence acquisition, applicability/structural eligibility, meaning and candidate formation, exact computation, interpreted judgment, composition, action and explanation. Preserve the host's decision semantics and required evidence. Apply in this order to each operation:

1. **Exact computation:** If the result follows mechanically from sufficient typed facts under a defined contract, use the existing deterministic code, query, parser, constraint or rule evaluator. This includes exact arithmetic, comparisons, date windows, identity/anchor checks, Boolean composition and supported relations. An exact check for absent evidence may itself be computable; the underlying proposition need not be false.
2. **Insufficient context or frontier:** Identify the material missing evidence, dependency, scope, ambiguity or candidate-space gap. Preserve the domain's unresolved disposition (structural UNKNOWN, semantic UNKNOWN, NOT_APPLICABLE, CONFLICT where defined). Do not replace it with a forced model estimate. If worthwhile, acquire evidence or use expansive inquiry to form/repair the context or frontier, then re-enter the decision. If sufficient context shows the proposition is genuinely unresolved, abstain according to the contract.
3. **Bounded semantic judgment:** When sufficient context and a lawful, typed decision frontier exist, but meaning-dependent discrimination remains, use a fit bounded semantic evaluator (a qualified model, specialist or human as appropriate). Examples: equivalence, semantic restrictions, rubric classification/ranking and interpreted applicability. Closed output syntax alone does not establish a bounded semantic problem. When no qualified mechanism exists, provide explicitly advisory judgment where permitted; do not claim qualification or deterministic truth.
4. **Expansive reasoning:** Use open-ended reasoning/inquiry when concepts, intent, hypotheses, candidate structures or solutions must be discovered or expanded. It can produce candidates and proposed interpretations, not executable authority by itself. Reassess formalization once the material meaning stabilizes.

This is conditional routing, not a fixed sequence of four calls. Hybrid results retain the exact/semantic split; exact operations remain exact even inside open-ended reasoning.

## Computational asset triage

Use when deciding whether to synthesize, retain, reuse or engineer computation; do not introduce a mandatory review for every script. Generation time (pre-task / in-task), reuse scope, provenance, execution determinism, correctness, operational reliability, maturity and authority are independent. Mature software carries accumulated applicable assurance from its contract, tests, operating history and defect correction, not just deterministic execution. Reuse mature suitable code and still-valid evidence instead of regenerating or revalidating solved mechanics. For example, an ad hoc SQL query over a mature database reuses the engine's assurance, not a guarantee of the query's business correctness.

Choose the smallest sufficient disposition:

| Disposition | When and treatment |
| --- | --- |
| Task-local / disposable | No justified durable reuse; complete the task with consequence-proportionate verification. Preserve required evidence/reproducibility, not unnecessary infrastructure. |
| Retained candidate | Continuity, evidence or plausible reuse warrants preserving code and its relevant basis; do not automatically certify, register as a tool, or engineer it. |
| Engineered reusable asset | A necessary invariant or credible lifecycle value (expected reuse, stability, avoided regeneration/revalidation or failure loss) warrants durable ownership, explicit contract and proportionate verification; route through existing software engineering, not a new pipeline. |
| Reuse existing / retire | Reuse applicable mature capabilities first; replace or retire obsolete ones when evidence supports it. |

Decide **execution assurance independently of retention/reuse**. A consequential one-off computation may require strong targeted verification; a trivial repeated mechanic may need only a focused check. Mandatory correctness, safety, integrity and authority contracts remain binding. Evidence for maturity is scope- and version-specific; age, author, persistence and repeated success alone do not qualify code. A one-off success is an observation, not a general reliability guarantee.

Apply MVL / Minimum Sufficient Change to reliability engineering: use the real affected execution path and the smallest verification surface that catches credible material failure; reuse valid contracts/tests/results; add recovery, edge-case or operational evidence only where an actual requirement or credible failure consequence warrants it. Do not create speculative frameworks, mandatory reports, blanket testing campaigns or duplicate approval gates. Decide by lifecycle value (generation, verification, execution, failure/recovery, engineering, maintenance and lost flexibility), not frequency or deterministic code volume alone. A task-local fix or needed assurance is not postponed pending learning. See [quality and evolution](quality-evolution.md) for evidence-driven asset and policy changes.

## When to compile a rule artifact

Compile through the existing owner only when required by the applicable normative/execution contract or justified by a current benefit such as independently versioned and composable decision semantics, repeatable application, explainability, governance, reuse or verification. The compilation decision is different from whether a predicate can be evaluated exactly.

Establish material meaning, applicability, exceptions, precedence and authority scope; source/version and evidence dependencies; typed predicates, outcomes and unresolved states; deterministic composition of exact facts and, when authorized, retained interpreted observations; compiler support and the applicable review/admission boundary. Verify positive, negative and meaningful contrast cases proportionate to the claim. Never describe the underlying interpreted judgment as deterministic because its composition or replay is deterministic.

An ordinary exact function or query is sufficient if the contract permits it. Incremental matching engines such as Rete are justified by actual shared conditions, joins, fact churn or incremental reuse; they are execution strategies, not normative authority or mandatory compilation targets. Preserve equivalence to full recomputation. A knowledge engineering choice must not introduce a new compiler or rules engine without a demonstrated need.

## Applications

- Research synthesis: open discovery of new concepts or relations; exact source/identity and benchmark arithmetic checks; bounded evaluation for stable typed relations if adequately grounded. Deliver descriptive knowledge when sufficient.
- Editorial review: open creation of narrative structure and revisions; bounded assessment of a defined semantic-preservation predicate where qualified; exact document-anchor checks, measured metric comparability and frozen comment/revision rendering. Editorial preferences are advisory. A reader's acceptance of an edit does not establish audience response; missing measured completion rate cannot be replaced by a model score.
- Legal review: preserve authoritative source, jurisdiction, applicability, effectivity, exceptions, and unresolved evidence. Compile supported normative semantics when the host requires it. Exact thresholds and composition remain deterministic; interpreted legal predicates may require bounded judgment under the declared frontier. Open-ended research or remediation remains advisory where appropriate. Neither a missing fact nor a draft interpretation is an established violation.

For material results retain the applicable rule/skill/contract version, source and occurrence, evidence basis, mechanism and actual result, limitations and concise justification in the existing record. Replay retained inputs/results with their pinned basis; do not silently rerun live inference and call it deterministic replay.
