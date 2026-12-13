# Research closure, attribution and specialist routing (conditional detail)

Load at research terminal interpretation/closeout or when a specific falsified hypothesis, successor choice or re-evaluation claim requires careful disposition. Do not preload for ordinary literature intake or while the current experiment is running.

## Falsification and negative knowledge

Never delete or silently reopen a falsified branch.

A falsified/retired hypothesis records:

- what claim was tested;
- exact scope/population;
- evidence that closed it;
- whether it is `FALSIFIED`, `NOT_SUPPORTED_WITHIN_SCOPE`, `SUPERSEDED`, or merely `UNRESOLVED`;
- what materially new evidence would be required to reopen it.

Failed trials are durable evidence, but a failed experiment is not automatically a falsified hypothesis.

## Closure

Research closes when the evidence supports one bounded disposition and the discovery state is updated.

Minimum closeout:

```text
Design goal
Uncertainty addressed
Evidence produced + provenance
Result / uncertainty interval
Coverage achieved / gaps and protocol deviations
Hypotheses eliminated
Hypotheses retained
Bounded conclusion + scope
Attribution / engineering disposition (ADOPT | QUALIFY | KEEP_CURRENT | STOP), change target and owner, actual transfer status
Comparable re-evaluation evidence / pending status / non-comparability
Primary follow-up: NONE | exactly one bounded question
Successor state: NOMINATED_NOT_AUTHORIZED | NO_AUTOMATIC_SUCCESSOR | BLOCKED
```

Use `UNRESOLVED` when intervals, reference quality, support, or confounds prevent a defensible branch.

A terminal experiment does not authorize implementation, admission, activation, deployment, or another experiment. Those remain owned by the destination workflow.

## Research-to-engineering evidence transfer

Research closure and engineering benefit are different claims. Every material decision-relevant result must have an explicit disposition at the existing research owner, linked to the affected engineering decision and its actual owner:

| Disposition | Engineering consequence |
| --- | --- |
| ADOPT | Evidence is sufficient for the declared use; route the concrete configuration, implementation, skill or specification change to its authorized owner. |
| QUALIFY | Evidence supports prioritizing a candidate but does not establish native or intended-use fitness; use the next necessary product operation or smallest discriminating native qualification. |
| KEEP_CURRENT | Evidence does not justify replacing the incumbent; retain the rationale and conditions that could change it. |
| STOP | No decision-relevant benefit or valid evidence supports further work under the current scope; preserve negative knowledge and reopening conditions. |

Record the exact affected decision, evidence reference and applicable limits, disposition, destination owner and next concrete action (or none), and actual delivery/qualification status in the existing roadmap, memo or plan. Link to the destination's actual implementation/configuration and acceptance when available. Research may close with a pending handoff; it must not claim adoption or benefit from a recommendation, a commit alone or a planned experiment. The destination workflow retains execution authority; no automatic model spend, deployment or approval.

Before choosing or revising a model, provider, prompt, Skill, retrieval strategy, representation or other research-informed mechanism, the engineering owner consumes directly relevant prior results. Compare the incumbent and candidate for the actual workload and contract, including source/evidence coverage, quality, end-to-end cost, latency, output budget and compatibility where material. Prefer the evidence-supported candidate for the next necessary native operation if suitable; explain any material departure from stronger applicable evidence. Do not transfer rankings across materially different tasks, treat a small exposed trial as universal proof, or rerun a closed experiment solely to restate its result. A prior direct-provider experiment can prioritize native qualification without proving native product performance. Reuse the existing evidence classification (`EXACT_REUSE | PARTIAL_REUSE | STALE`).

Assess the realized benefit at the ordinary destination acceptance boundary: actual effective configuration, target execution, result quality and relevant cost, without a separate reporting or test campaign. If a finding does not affect a current decision, record that limitation rather than create work for its own sake. Keep research, engineering and product outcomes distinct; no additional ledger, approval gate or workflow engine.

## Apparatus failure versus scientific failure

A failure of protocol-to-apparatus conformance, implementation, data/reference integrity, resource delivery or measurement may invalidate an observation without testing the intended hypothesis. Preserve the actual inputs, failure boundary, consumed resources, valid partial evidence and invalid denominators. Do not count a successful but wrong-task run as a scientific negative, or erase an invalid run after repair.

When the defect is concrete and narrowly repairable, isolate it with the smallest reproducer or conformance check, retain the original result, and propose only a bounded corrected run if the research question still warrants it and authorization/budget permit. Preserve the intended scientific protocol and unaffected controls. Version any changed measurement basis; if comparison cannot be restored, say so. Reusing exposed materials can be appropriate for explicitly labeled development diagnosis, not independent confirmation. Do not use prior answers to tune a purportedly apparatus-only repair. A valid negative/null or unexplained consequential pattern instead informs hypothesis refinement via external grounding below; do not repeatedly repair a correct apparatus to obtain the preferred result.

## Learning gain and attribution

Preserve observed scores under their original contract even when later evidence changes their interpretation. An output-custody or other apparatus defect can explain a scored miss without establishing that the actor's business result was wrong; do not silently rescore, replace denominators or credit its removal as learning. Identify the earliest evidenced divergence and its connection to the measured outcome. Retain unresolved alternatives rather than inventing counterfactual scores.

In sequential learning, separate pre-treatment outcomes from outcomes after a relevant artifact became effective. Check actual prior exposure, including discarded attempts, before attributing first-task differences to learning. A recorded invocation, accepted artifact, subsequent consumption or higher score establishes a different claim from causal benefit. Attribute improvement only with comparable evidence that distinguishes learning from initial state, apparatus, configuration, resource and stochastic differences; otherwise report observed gain, supported mechanisms and unresolved causal attribution separately. Reuse retained traces first; no automatic rerun, additional approval gate or separate evidence ledger.

## Risk-proportionate evidence-to-claim review

Before accepting a consequential research claim, trace it back to the actual task/condition, evidence receipts and reduction/measurement path, not just a summary, manuscript, PASS label or aggregate score. Verify that cited results exist, correspond to the declared comparison and support the claim's scope; distinguish measured, inferred, invalid and unmeasured effects. Use deterministic evidence checks and targeted raw-input/output inspection first. Where residual methodological judgment risk justifies the cost (e.g., consequential claims, disputed validity or confounded comparisons), seek a fresh-context critical review, optionally another model family or an independent qualified reviewer. Keep provenance, actual reviewer independence and the limitations of model review explicit. A different model does not by itself establish scientific independence or validity. Do not mandate cross-model review for every MVL, create parallel audit ledgers, repeat equivalent checks, or require a separate report. A review may narrow a claim or justify STOP without new execution.

Precedent: [ARIS experiment-audit](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/0a6382cd10d4507d9b5ae60b6884fbd6a15c8ece/skills/experiment-audit/SKILL.md) and [result-to-claim](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/0a6382cd10d4507d9b5ae60b6884fbd6a15c8ece/skills/result-to-claim/SKILL.md) inspect raw artifacts and verify claim/evidence correspondence. Borrow the mechanism selectively; their broader review framework and performance are not qualified here.

## External grounding at a research wall

A material negative/null result, unexpected tradeoff, recurring failure, or failed assumption that changes the research frontier triggers a second targeted search **before recommending an adaptation or successor experiment**. If directly relevant cumulative evidence already supports STOP and neither an adaptation nor successor is proposed, close without a redundant literature search; preserve the result and reopening conditions. This is not another authoring census or a reason to interrupt a frozen run. First preserve and localize the actual observation; distinguish apparatus/transport failure from a valid scientific negative. Routine operational faults stay with their ordinary debugging owner unless they materially change a research claim.

Search public papers, replication and negative-result reports, engineering notes, and relevant GitHub/open-source code using the observed failure mechanism, affected stage, comparator, and conditions, not just the original topic or preferred remedy. Ask:

- Has the same phenomenon been independently observed, or does a stronger counterexample contradict our explanation?
- What mechanism and boundary conditions were actually measured (data, model, representation, budget, implementation, evaluation)?
- Were proposed remedies tested against adequate controls, and where did they fail?
- Does this evidence corroborate the local observation, merely suggest an analogy, or identify a different unresolved cause?

Compare original claim-bearing evidence and implementation where available. Treat shared assumptions, shared datasets, overlapping authorship and weak controls as limits on independent corroboration. External agreement can strengthen a diagnosis, but cannot establish local causality, qualify a changed implementation or erase a negative result. Lack of a match is not proof of novelty or a reason to keep experimenting. If search is unavailable, state what remains unverified.

Use the search to eliminate redundant trials, refine the smallest remaining uncertainty, or STOP. Record the relevant references, condition/mechanism match or mismatch, and decision in the existing research owner; no extra checklist, report, approval gate, retrospective protocol change or automatic rerun. A wall can be a useful terminal result. This checkpoint is more targeted than the initial literature intake because concrete observed evidence now constrains the search.

## One-next-question-or-stop rule

After closeout, apply the [decision sensitivity across the research program](discovery-frontier-workflow.md#decision-sensitivity-across-the-research-program) test to the cumulative evidence and current design/scientific decision, not only the latest open uncertainty. If credible positive, negative and inconclusive outcomes would all preserve the same decision, stop the research branch even when some mechanisms remain unexplained. Retain those limits and reopen only on a material new requirement, failure mechanism or evidence that could change the decision. A known engineering defect with a sufficient correction is handed to its ordinary implementation owner; do not turn the handoff into another research trial. Do not start another candidate sweep merely to obtain a positive result.

- choose **zero** next questions when the design decision is sufficiently resolved, the evidence basis is inadequate without a specific repair, or no remaining experiment has positive bounded information value;
- choose **one** primary next question when evidence identifies the smallest unresolved boundary that can change the design decision;
- do not fan out into several speculative experiments just because several are interesting.

Parallel research is allowed only for genuinely independent uncertainty nodes with separate owners/evidence and no shared protected basis that would invalidate independence.

A useful conceptual objective is:

```text
next experiment value
  ~= expected decision-relevant uncertainty reduced
     + downstream decisions unlocked
     - evidence/compute/time cost
     - duplication/confound risk
```

Do not pretend this quantity is numerically calibrated unless the project has a real value-of-information model.

## Specialist routing

This skill decides **what research operation is justified next**. Delegate the operation itself when a specialist skill exists:

- literature/system comparison -> literature-review / research skill;
- hypothesis formation -> hypothesis-generation;
- experiment construction -> experimental-design;
- statistical inference -> statistics/data-analysis;
- system/evaluator qualification -> evaluation skills;
- engineering design after research resolves a project choice -> brainstorming/design workflow.

Return to this skill after the specialist operation to update the uncertainty frontier.

## Anti-patterns

Do not:

- begin external discovery or nominate a new model/tool/candidate before reconstructing the maintained project evidence state;
- treat a new paper, benchmark, leaderboard result, repository, or model family as permission to reset the research program;
- start with a preferred solution and collect confirming papers;
- open a new experiment because a previous result was "interesting";
- repeat a closed experiment under a new name;
- treat model/provider comparison as diagnosis when data/interface/representation uncertainty is unresolved;
- treat aggregate accuracy as causal attribution;
- treat benchmark presence as claim coverage, reproducibility as validity, or a recorded lesson as demonstrated improvement;
- let protected test evidence leak into hypothesis or threshold formation;
- convert `UNKNOWN` into failure or zero;
- create multiple competing research ledgers;
- let the discovery map become implementation or governance authority;
- continue optimizing after the design-relevant uncertainty has closed.

## Output for a new research action

Before substantive execution, produce or update the smallest sufficient discovery context:

```text
Design goal:
Current frontier:
This thread addresses:
Already closed / ruled out:
Evidence reusable:
Evidence gap addressed:
Candidate non-duplication delta:
Competing explanations:
Discriminating action:
Benchmark / evidence coverage: claims -> cases/population; gaps; development/protected split
Auditable evaluation protocol: reference; baseline/controls; denominator; scoring/uncertainty; failure handling; frozen decisions; provenance
Result-driven improvement / decision loop: attribution -> bounded change/owner -> comparable re-evaluation, or retain/reject/STOP
Possible outcomes -> concrete decision/action -> next state or STOP:
Stop condition:
Owner:
```

Then perform only the research needed to resolve that node.

## Output at closeout

```text
Uncertainty:
Disposition:
Evidence:
Coverage achieved / gaps:
Protocol validity / deviations:
What is now ruled out:
What remains possible:
Design implication:
Result attribution:
Engineering disposition / change target / owner / actual transfer status:
Comparable re-evaluation result / pending status / non-comparability:
Primary follow-up:
Authority boundary:
```

The measure of progress is not the number of experiments completed. It is the amount of decision-relevant uncertainty removed without losing provenance, alternatives, or scope.

