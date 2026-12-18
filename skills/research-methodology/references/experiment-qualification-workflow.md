# Experiment evaluation protocol and evidence qualification (conditional detail)

Load when a specific empirical experiment, evaluator, benchmark, training intervention, or evidence interpretation needs depth beyond the root. The root's mandatory three-part validation and actual-scientific-authority boundaries remain in force.

## Three-part research validation contract

Every research proposal MUST state **what evidence covers, how its conclusions can be checked, and how each result changes the next decision**. Make these three parts explicit in the existing owning plan or memo; reuse qualified evidence and protocols by reference instead of creating another document or benchmark.

For empirical research and system-improvement proposals, all three parts are required before decisive evaluation. For literature, theoretical, or exploratory work, specify the proportionate evidence basis, review/proof/probe method, and decision loop; explain any inapplicable benchmark or statistical element. Exploration may form hypotheses, but evidence used to form a claim is not independent confirmation of it.

### 1. Benchmark / evidence coverage

- Map each claim or capability to representative tasks, cases, or evidence, the target population, and explicit uncovered scope. Use an existing benchmark, native case corpus, deterministic tests, literature, or proof obligations as the claim requires; do not force a public leaderboard or a new benchmark.
- Include relevant positive, negative, boundary, and failure cases. For usage-derived cases, state sampling, frequency/severity, and selection bias; a collection of reported failures alone does not establish production-wide performance.
- Separate development/diagnostic cases from protected evaluation evidence. Identify frozen dataset/case versions, splits, leakage risks, and any freshness or distribution limits before interpreting aggregate scores.

### 2. Auditable evaluation protocol

- Establish that the reference, evaluator, and metrics actually test the claim and are independent enough for the inference. Reproducible scoring alone does not establish validity; inspect disagreements and reference gaps before attributing a model or system deficit.
- Freeze the comparison basis before inspecting decisive/protected outcomes: baseline and intervention, material variables and controls, population and full denominator, scoring/aggregation, uncertainty treatment, resource budget, and success/failure/inconclusive/stop rules. Declare any adaptive or sequential decision rule in advance.
- Distinguish semantic `UNKNOWN`/abstention, missing or disputed reference, invalid apparatus/run, and actor failure. Preserve their counts and treatment; do not silently drop them or turn them all into zero. Count genuine task failures under the declared valid scoring rule.
- Preserve the identities, raw outputs, reduction procedure, exclusions, deviations, and provenance required by **Evidence discipline** so another reviewer can reconstruct the conclusion and its limits. State material reproduction limits explicitly.

### Conditional evaluation of detectors and monitoring

When a claim concerns prediction of failure, monitoring, escalation or verification-resource allocation, qualify only the comparisons necessary for the decision:

- Define the independent outcome, prediction time, intended intervention and relevant failure strata, including material near-misses that appear successful but violate a decisive requirement. Sample near-misses according to consequence and plausible detection difficulty; do not treat model confidence or perceived task difficulty as a substitute for risk, or presume a universal failure-severity ordering.
- Use decision-relevant simple baselines (e.g., no monitor, prevalence/always-alert, available observable task or progress features, incumbent checks). Compare at an operational threshold or matched alert/review budget selected on development evidence, not the protected test set. Where material, report precision, recall, false alarms, missed critical errors, intervention opportunity and cost alongside discrimination/calibration; a favorable aggregate AUROC or F1 does not itself establish incremental operational value.
- Match the statistical unit to the claim: for episode-level outcomes use episode-level estimates or account for clustering of steps, retries and repeated task identities. Separate development/validation/test by task or other relevant independence unit; control plausible confounds such as task difficulty, trajectory length, timing, action identity and prior exposure. Inspect failure strata and uncertainty without turning every candidate confound into a mandatory study.
- Distinguish predictive association from a tested causal intervention and final outcome improvement. Evaluate interventions on independently assessed actual outcomes, not merely detector scores, alerts or changed behavior; see [intervention placement](intervention-placement-and-search.md#observability-is-not-controllability). Keep negative and inconclusive effects and explicit scope limits.

This conditional guidance does not add a universal monitor, review step, metric suite or experimental gate.

### 3. Result-driven improvement / decision loop

- Before execution, map possible results to retained/eliminated hypotheses and zero or one next decision. At closeout, connect the actual evidence to attribution, the smallest justified change target and its owner, and a comparable re-evaluation or an evidence-supported retain/reject/STOP disposition.
- Attribute before adapting: distinguish data/reference, evaluator, implementation, representation/ontology, model, routing/workflow, and policy causes. Real-use corrections are candidate evidence, not automatic ground truth or authority to change the ontology. Preserve unresolved attribution when evidence cannot distinguish causes.
- If a change is justified, specify the bounded candidate/version, regression coverage, comparison basis, and retain/revert/stop rule. Keep failure-driven diagnostic cases useful for regression while reserving fresh independent or properly protected evidence for broader improvement claims. Do not repeatedly tune against a supposedly held-out set.
- If a benchmark, ontology, label, scorer, or acceptance-contract change alters the measurement basis, version that basis and re-evaluate both baseline and candidate under it where valid. Otherwise report non-comparability; a score increase across different bases is not evidence of improvement.
- Record a proposed or completed change and its re-evaluation status separately. Claim improvement only when comparable evidence supports the stated quality/cost/scope claim; an updated memo, completed experiment, or proposed repair is insufficient. Negative or inconclusive evidence may complete the decision loop without a change or another run.

This contract specifies research completeness, not an autonomous optimization mandate. Preserve the one-next-question-or-stop rule, existing ownership, and the separation of evaluation, implementation, admission, and activation authority.


## Experiment admissibility

A research experiment is eligible only when all are true:

- it addresses a named live uncertainty;
- benchmark/evidence coverage, an auditable evaluation protocol, and the result-driven decision loop are explicit under the three-part contract;
- the expected outcomes are defined before protected results are inspected;
- the changed variable(s) are explicit;
- nuisance/confound controls are adequate for the claim;
- references/evaluators are independent enough for the intended inference;
- evidence and measurement identities can be retained;
- success, failure, uncertainty, and stop conditions are frozen;
- each material outcome maps to zero or one primary next question;
- the experiment has a finite budget;
- it does not duplicate an already-qualified experiment without a specific non-duplication delta.

Prefer the smallest experiment that can produce the first defensible decision-changing insight.

## Apparatus qualification and tiered evaluation

Inspect actual inputs and outputs for task/measurement agreement, interventions, controls and resource feasibility. For learning, establish actual target execution, output delivery, baseline state and temporal treatment exposure. Keep a runner a fixture, not an alternate runtime; label any bypass and narrow the claim. Use minimum sufficient native implementation and offline checks first; separately authorized live calibration is for uncertainty offline evidence cannot resolve. An oracle or attainable upper bound can prevent fruitless optimization. No mandatory pilot or automatic rerun.

### Protocol-to-apparatus conformance

The existing scientific protocol owns the intended task, conditions, measurement, evidence basis and decision rule. Freeze that basis before decisive evaluation; construct the apparatus from it instead of allowing generated code, task templates, defaults or setup scripts to independently redefine the science. Use one authoritative value for shared parameters and task objectives where practical. A protocol hash, successful compile, passing syntax/schema checks, or reproducible replay alone does not establish scientific conformance.

Before consuming decisive resources, inspect the real assembled path that will produce and reduce evidence. Qualify only dimensions material to the current claim:

- **Semantic fidelity:** compare the actual fully rendered task/input (including inherited instructions, substitutions, data/source scope and any system/tool context) with the scientific objective and evaluation construct; inspect each materially different template/condition. A prompt about the wrong task can execute perfectly and invalidate the comparison.
- **Intervention fidelity:** check actual conditions, assignment/order/counterbalancing where relevant, baseline parity and the intended changed factors; declared factorial interactions are valid interventions, not a requirement to change exactly one variable in every experiment. In learning comparisons, disabling updates is not evidence of a clean baseline: establish effective initial skill/memory/context versions, reset/restore scope, and prior exposure or contamination from other arms, sessions or discarded attempts. Check material differences in non-learning conditions.
- **Measurement fidelity:** check the actual observation-to-score path, output schema, reference, denominator, invalid/abstention handling and discriminating controls. Verify the real output handoff: the evaluator can read the intended artifact bytes/state in its own scope, including after any process/container transition, and is scoring that result rather than a stale, missing or alternate-path artifact. For materially distinct product entrypoints or storage lifecycles, use an existing witness or cheap known-positive/negative or boundary fixture that exercises the actual custody path. A producer's success message, valid schema or runnable verifier alone does not prove delivery or valid measurement.
- **Claim-bearing artifact fidelity:** when the evaluated object is an already-produced or persisted artifact, assess its exact native result (independent readback where applicable). Prefer direct assessment or deterministic, demonstrably lossless extraction of existing fields to asking a model to regenerate meaning solely for scorer compatibility. Check the actual artifact-to-score transformation with the smallest relevant retained witness: preserve correct and incorrect semantics, provenance and identity. If equivalent typed mapping is unavailable, assess the native representation or report the mapping unsupported/unmeasured; do not invent fields. An intentional semantic transformation is a distinct intervention or output, not a faithful readout. Attribute any divergence at its earliest evidenced stage, preserve frozen historical scores and distinguish artifact integrity, correctness, delivery and authority. This is not a new gate, mandatory representation, or ban on necessary interpretation.
- **Effective input separation:** for protected-evidence comparisons, stage only permitted inputs and keep solutions, references and evaluator material outside the actor's effective context and reachable filesystem. Check the resolved child configuration and actual input/mount scope with the cheapest sufficient provider-free inspection, not just declared manifests, read-only flags or prompt scans. Reuse unchanged verified isolation; retain exact input identity and distinguish actor self-checks from independent assessment. Count invalid apparatus and auxiliary calls separately from valid actor work; suppress incidental model-backed presentation work through existing configuration where it is outside the claim, without removing a measured mechanism.
- **Resource feasibility:** verify the actual input/output capacities, time, hardware, tool access and cost constraints can support the intended evidence. Consider truncation, incomplete output and failure classification. A nominally valid budget does not prove a complete answer will fit.
- **Execution fidelity:** verify the intended real model/system, data/version, configuration, entrypoint and result capture. A research runner is a fixture and deterministic driver, not a replacement for the system under test: stage inputs, use its supported entrypoint and configuration, observe native events, relay predeclared external feedback and independently assess retained results. Do not implement the measured cognition, orchestration, learning or execution in the driver. Trace the actual claim-bearing component path (including material identity, routing, authorization and persistence seams); disclose direct-provider, proxy, non-default approval or other bypasses and restrict the claim accordingly. Explicit component/direct-model controls remain valid within their labelled scope. Do not substitute a mocked or reduced setup for the claim-bearing path. Starting a product or pinning its revision while a separate actor/learner produces the scores does not evaluate that product. For a learning treatment, use actual invocation and attributable artifact evidence: prior observation, update/disposition, effective version and subsequent eligible task consumption. A loaded artifact establishes exposure, not benefit. Verify these distinctions only to the depth material to the claim; reuse the first planned valid task or existing evidence when sufficient.

Reuse verified apparatus, unchanged invariants and existing tests. Inspect one representative actual rendered case per materially distinct path plus targeted contrasts needed to detect meaningful divergence. Prefer construction from authoritative protocol values, deterministic comparisons, offline dry runs and existing checks over new infrastructure. Record the minimum useful result in the existing experiment owner. Repair a conformance defect before decisive execution or state the precise unresolved validity limit; this is a scientific eligibility decision, not an additional human approval ceremony.

### Tiered evaluation: qualify, observe signal, qualify the claim

Spend resources progressively, with tiers selected by the intended claim:

1. **Apparatus:** cheapest sufficient static/assembled-path inspection, deterministic controls and offline replay; use one bounded real smoke/calibration only for an unresolved material live-path or resource-feasibility question.
2. **Signal:** the smallest valid discriminating experiment. A reduced-scale run may supply exploratory evidence within that scope; do not extrapolate to a larger or materially different regime.
3. **Claim qualification:** expand coverage, replication, scale or independent evaluation only when the intended decision/claim actually requires it. Reuse earlier valid results when their basis remains comparable; STOP at the first sufficient bounded result.

These are evidence levels, not three mandatory campaigns. A small experiment can itself be decisive for a narrow development decision. Budget any calibration within the authorized scope, use development/non-protected cases, separate calibration identities/results from decisive evidence, and freeze the qualified apparatus before decisive outcomes are inspected. Do not repeatedly tune against held-out evidence or automatically retry invalid runs.

### Conditional oracle bounds and opportunity checks

Before optimizing an uncertain component, use an existing theoretical bound, feasible reference/oracle control, or inexpensive headroom calculation when it can distinguish a component limitation from another bottleneck or avoid an otherwise costly experiment. For example, supply known-complete evidence to isolate a reader from retrieval; an oracle with privileged labels or evidence is diagnostic, not a deployable competitor or a fair end-to-end score. A feasible reference establishes opportunity, not guaranteed model performance; an empirical oracle result is not necessarily a mathematical upper bound. Disclose privileged information and cost differences; keep hidden references out of candidate selection, and do not require a new oracle experiment when existing evidence already resolves the decision.

Methodological precedents (mechanisms inspected, not dependencies or independent qualification of this skill):
- [ResearchAgentLab, Protocol Before Code — scientific conformance](https://github.com/hncpyj/research-agent-lab/blob/abb4b90d6a8676eed4cb43480eaa2891ad6b41a9/agents/scientific_conformance.py) and [failure corpus](https://github.com/hncpyj/research-agent-lab/blob/abb4b90d6a8676eed4cb43480eaa2891ad6b41a9/research_logs/failure_corpus/README.md): protocol drift and wrong-task apparatus can survive executable checks; borrow conformance, not the full control framework. Some failures are incident records rather than controlled results.
- Zimmer et al., [The Agentic Researcher (2026)](https://arxiv.org/abs/2603.15914), [instructions at inspected revision](https://github.com/ZIB-IOL/The-Agentic-Researcher/blob/82d1e3fec5f78863c70c015d2090b9823966e97b/INSTRUCTIONS.md): repair implementation failures, evaluate in tiers, bound attainable improvement. Adapt scale and scope to the actual claim; do not mandate full evaluation or single-factor designs.
- [RE-experiment, execution preflight](https://github.com/Research-Equality/RE-experiment/blob/0e160fc4df711c1ef3c91eb194f62bd87acc3efa/skills/execution-preflight/SKILL.md): resource and runnable-path checks; environment readiness alone does not establish scientific validity.

## Evidence discipline

Separate:

```text
external source result
!= model inference
!= project-specific direct evidence
!= adopted research law
```

For claim-bearing evidence, preserve as applicable:

- source/dataset identity and lineage;
- split/population identity;
- model/scorer/evaluator identity;
- governing experiment/measurement contract;
- code/config/runtime identity where material;
- raw results sufficient to reproduce reduction;
- uncertainty method;
- exclusions and invalid-run treatment;
- production time and immutable hashes/commits;
- governing scope and explicit non-claims.

A result does not become current evidence merely because it is reported now.

