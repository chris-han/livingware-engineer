# Intervention Placement and Research Search

Use this reference when agent improvement could target evidence/context, execution scaffolding, model behavior, or research-search diversity. Reuse the owning plan and evaluation contract; do not create another ledger or an autonomous optimization loop.

## Two steering points

Use the diagram as a conditional decision map, not a mandatory experiment itinerary. Steering point 1 chooses the intervention surface; steering point 2 chooses how to search within one already-authorized experiment. A plateau alone establishes neither a model deficit nor an idea basin.

```mermaid
flowchart TD
    A["Named uncertainty and qualified evidence"] --> S1{"Steering 1: Which intervention is supported?"}
    S1 -->|"Evidence or context gap"| E["Repair what the actor sees"]
    S1 -->|"Execution or harness defect"| H["Repair how the actor executes"]
    S1 -->|"Learnable residual qualified"| W["Nominate bounded weight intervention"]
    S1 -->|"Attribution unresolved or no decision value"| X["Repair evidence basis or STOP"]

    E --> P["Bounded candidate and frozen evaluation contract"]
    H --> P
    W --> P
    P --> S2{"Steering 2: Search-diversity uncertainty and branching authorized?"}
    S2 -->|"No; experiment otherwise eligible"| C["Use existing search within budget"]
    S2 -->|"Yes; opt-in experiment"| F["Preserve workspace and constraints; fresh-context branches"]
    F --> B["Explore under matched total budget"]
    B --> R["Select on development evidence; independently recheck winner"]
    C --> V["Comparable evaluation and protected confirmation where required"]
    R --> V
    V --> D["Retain, reject or unresolved; zero or one next question"]
```

For a weight-transfer claim at steering point 1, use the harness-by-weights comparison below. For a search-mechanism claim at steering point 2, compare continuous search, reset only, fork only, and fork plus reset when needed. If the experiment itself is not admissible or authorized, stop before either search route. Selection and evaluation produce evidence and candidates; admission and activation remain separate transitions.

## Diagnose before choosing the lever

Apply the existing model-training qualification before nominating parameter learning. For harness or search changes, inspect the same material alternatives proportionately:

- **Evidence and representation:** determine whether the required facts, dependencies, scope, polarity, and relationships actually reach the actor.
- **Execution and harness:** distinguish blocked valid actions, parsing/interface defects, repeated actions, premature termination, and exhausted budgets.
- **Content and discrimination:** inspect quality on comparable valid completed cases with sufficient evidence, rather than attributing every low score to the model.
- **Search diversity:** investigate whether comparable independent trajectories find materially different solution families while one lineage repeatedly refines the same approach.

Treat the first observed failure signal as a diagnostic entry point, not an identified root cause. Preserve overlapping signals and unresolved attribution. A rising share of content failures may reflect repaired process failures exposing previously hidden cases; compare counts, denominators, and common completed cases before claiming content regression.

Separate changes to **what the actor sees** from changes to **what the actor does or writes**. Record the intervention surface and the evidence needed to attribute its effect. A plateau, aggregate gap, or unsuccessful non-parametric recipe does not establish a universal harness ceiling or a requirement to train.

For tasks whose declared scoring gives valid non-delivery zero, report delivery rate and quality among delivered results separately; their product is the aggregate score. Do not apply this decomposition to invalid apparatus, disputed references, or semantic UNKNOWN by silently scoring them zero.

## Observability is not controllability

For a proposed monitor, reflection loop or adaptive harness, distinguish three claims: detection of a real outcome-relevant error or risk; the causal appropriateness and actual delivery of a feasible intervention; and improvement of the independently verified native outcome. An informative signal (including model confidence, self-report, judge score or internal representation) establishes neither self-awareness nor a causal control variable. A changed trajectory, extra reflection, warning or improved intermediate score is not evidence of improved final results.

Use the [conditional detector evaluation guidance](experiment-qualification-workflow.md#conditional-evaluation-of-detectors-and-monitoring) to establish incremental information value before adding monitoring. Route an observed risk to its smallest evidence-supported owner; distinguish missing information, execution defects, goal deviation and substantive near-misses. Prefer direct artifact/constraint comparison or existing deterministic checks where sufficient. For an empirical claim about a signal-triggered intervention, compare the smallest feasible matched controls: incumbent/native behavior, detection-only when needed to isolate effects, and the proposed intervention. Assess actual outcome quality, intervention harms (including interference with correct work), and total-loop cost. Do not require all arms if existing evidence resolves the relevant contrast.

Optional interventions must earn their cost; preserve actor freedom where binding requirements are met. Model self-assessment or absence of an alert is not independent evidence of satisfying a material correctness, safety or authority requirement. Existing mandatory controls remain binding regardless of detector performance. Retain null, adverse and inconclusive results with their uncertainty; absence of observed improvement under one treatment is not proof that no useful intervention exists. No automatic reflection loop, probe dependency, monitoring gate or experiment is authorized here.

## Baseline-first skill intervention and bounded escalation

For a material skill or optional cognitive-guidance improvement claim, distinguish the native actor without the optional treatment, the unchanged initial skill (when one exists), and the smallest candidate rewrite or removal. Hold task, model/configuration, allowed context and tools, authority, output custody and independent evaluator comparable. Reuse valid existing controls; add only decision-relevant cells. Do not remove mandatory policy, task-specific evidence, authorization, tools or deterministic correctness checks to manufacture a no-skill baseline.

Diagnose missing knowledge/capability separately from unnecessary or conflicting guidance. If the native actor already meets the acceptance criterion at sufficient reliability and cost, stop optional optimization. Prefer a minimal targeted rewrite/removal or missing-information intervention over agentic search. Escalate to iterative optimization only for a named residual gap, a plausible mechanism, explicit authorization and a bounded positive decision value. This is a conditional escalation policy, not a mandatory three-run experiment or a claim that simple rewriting is universally superior.

For empirical improvement claims, preserve protected transfer evidence, distinguish initial-skill repair from lift over native performance, report valid delivery and quality with uncertainty, and account for both development/optimization and subsequent execution costs. A repaired injected error or improved training score alone is not generalization; a ceiling effect on easy tasks is not evidence about harder tasks or weaker models. Keep skill admission, institutional authority and runtime activation separate. No automatic reruns, behavioral-learning campaign or successor experiment follows from this guidance.

## Cross harness and weights when transfer is the question

When claiming that training internalizes a harness benefit, compare the four relevant cells on one frozen evaluation basis:

| | Base weights | Candidate weights |
| --- | --- | --- |
| Original harness | Baseline | Weight transfer |
| Candidate harness | Runtime contribution | Combined effect |

Estimate weight transfer, runtime contribution, and interaction using comparable tasks, operational budgets, and uncertainty reporting. Reuse valid cells when their identities remain comparable; do not require four expensive runs for unrelated research. Development evidence selects treatments; protected evidence confirms the bounded claim.

Keep information-bearing context mechanisms unless direct evidence shows they are dispensable. Training does not establish that unavailable task-specific evidence can be removed. Distillation of behavior also does not authorize removal of governance, deterministic verification, or permission boundaries.

Calibrate measurement noise for the actual task and environment. Do not copy a paper's numeric improvement threshold, rollout count, or LoRA recipe as a universal default. Search-winner scores need independent remeasurement or a declared selection-aware procedure, and broader improvement claims need protected confirmation.

## Optional fresh-context branch exploration

Treat Fork-and-Flush as an **opt-in research-search candidate**, not a default workflow, recovery ritual, or source of extra compute authority. Use it only within an authorized finite experiment whose named uncertainty concerns exploration diversity. Updating this reference does not authorize a behavioral-learning run.

At a declared checkpoint:

1. Preserve an immutable workspace basis, verified artifacts, provenance, negative results, evaluator/split identities, remaining budget, and authority constraints.
2. Start isolated continuations with fresh conversational contexts. Retain the task and binding facts/constraints; allow hypotheses and solution explanations to be formed again. Inspect retained notes for assumptions that could preserve the same anchoring.
3. Give each continuation the declared exploration allowance. Account for total model tokens/cost, evaluator calls, tool/runtime and relevant training compute across all branches; lower wall time is not lower total cost.
4. Select under the frozen development protocol, independently recheck the winner as required by that protocol, and continue only within the existing authorization. Preserve losing evidence when it prevents repeat work.
5. Emit a bounded candidate or STOP. Branch selection is not implementation approval, model admission, activation, or authorization of a successor experiment.

Parallel alternatives for one uncertainty are treatment replicates inside one owned experiment, not several speculative successor questions. Preserve the root skill's one-next-question-or-stop rule and existing parallelism permissions.

Before promoting this strategy to a default, run the smallest decision-relevant matched-budget comparison of continuous research, context reset only, branching only, and branching plus reset when those cells are needed to identify the mechanism. Freeze schedules and selection rules in advance. Include selection cost and unchanged correctness/retention obligations; report inconclusive outcomes without automatic further search. Do not copy fixed fan-out counts or cadence from external experiments without local justification.

## External evidence and adoption limits

- Yuan Tian, Bing Hu, Hao Wang, Binghang Lu, and Fang Wu (2026), *Harness Evolution Hits a Ceiling: When Weight Training Should Begin*, arXiv:2610.11655v1, https://doi.org/10.48550/arXiv.2610.11655. Supports using failure composition and a harness-by-weights comparison to investigate intervention placement. DeepPlanning results show transfer of some behavioral gains; WebArena-Lite provides a counterexample where added page visibility was not reproduced by training. The reported ceiling depends partly on the diagnostics exposed to the proposer; first-signal labels do not establish causal ownership. These benchmark results do not validate this workflow or a project's training need.
- Ziyang Cai et al. (2026), *Fork-and-Flush: Escaping Idea Basins in Autoresearch Agents*, arXiv:2610.07447v1, https://doi.org/10.48550/arXiv.2610.07447. Supports testing workspace-preserving fresh-context branching as a search-diversity intervention. Matched-budget experiments and fork-only/flush-only ablations support the candidate on the studied tasks. Aggregate gains use min-max normalization; functional-similarity maps are supporting evidence, not proof of a causal landscape. Results on strong coding agents do not establish benefit for small local models, legal decisions, or Livingware's default workflow.

- Akhil Kasturi, Sahil Sen, Elias Lumer, and Vamse Kumar Subbiah (2026), *Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents*, arXiv:2612.08318v1, https://arxiv.org/abs/2612.08318v1. A four-task SkillsBench preprint (375 runs; three tasks with held-out items) reports strong no-skill and simple-rewrite controls relative to the tested agentic optimizers, with higher optimizer cost. Supports baseline-first comparison and bounded escalation as methodology, not universal skill ineffectiveness, local causal benefit or a production-admission claim.

- Kamal Sherawat, Sheng Liu, Morteza Ziyadi, and Ming Jin (2026), *Do LLM Agents Know When They Will Fail? Probing Trajectory-Level Outcome Signals in Interactive Decision-Making*, arXiv:2612.09388v1, https://arxiv.org/abs/2612.09388v1. The preprint studies five models in two interactive environments; trajectory-outcome probes show discrimination, near-miss separation is weaker in the studied setting, and the tested activation-patching interventions do not improve final reward. Supports distinguishing predictive information, operational monitoring value and causal intervention benefit. Limited white-box settings and intervention samples do not establish universal uncontrollability, model self-awareness or a need for hidden-state probing, new monitors or mandatory reflection. See sections 3.3, 4.3, 4.5, 4.6 and supplementary limitations.

Adopt the diagnostic and evaluation guidance as methodology. Keep universal ceiling claims, automatic training switches, and default Fork-and-Flush effectiveness as unvalidated hypotheses. Preserve external evidence, project synthesis, measured local benefit, and authority transitions as separate claims.
