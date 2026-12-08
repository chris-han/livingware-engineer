# Token-Efficient Execution Policy

**Purpose:** reduce avoidable generation and repeated context without reducing implementation correctness, user transparency about material risk, security, verification, or repository/host requirements. Applies to long-running plan execution and subagent orchestration; low-risk short tasks should not acquire a new process gate.

## 1. User-visible communication: silent by default

- **Do not narrate routine tool calls.** No obligatory pre-tool or post-tool sentence, status per test, tiny commit, subagent dispatch, poll, task change, successful checkpoint, or ordinary recovery.
- User-visible intermediate updates are **exceptional**: a material blocker requiring user action; consequential change in scope/authority; meaningful new failure or risk that changes the expected outcome; or a substantial independently useful milestone when a long-running host/user workflow needs one. When required, give **one compact sentence or paragraph**, not a chronological task log. Continue autonomously unless the User Intervention Necessity Test applies.
- Subagent waiting: continue local work and internally reconcile children on bounded waits. **Do not emit one user-visible update per wait/poll.** Report only a genuine stalled dependency or material finding, respecting any higher-priority host progress requirement.
- Preserve a concise final handoff with actual outcome, scope, verified evidence, unresolved limitations, commit/path references and any user action. Do not mistake silence for permission to omit material failures. Higher-priority host requirements and explicit user progress preferences override this default.

## 2. Keep tool output bounded and falsifiable

- Prefer targeted paths, symbols, line ranges, diffs and short status commands over whole-repository listings, full-file rereads and repeated searches for settled owner maps. Reuse source/commit hashes and re-read when code changed or evidence is stale.
- Run the repository's existing runner with quiet/failure-only options (or a bounded wrapper that preserves exit status and exposes failures). On success return only exit status and a one-line scoped PASS/count summary; for a successful build, exit status suffices. Mention consequential warnings and material skips only. Do not print per-test successes, routine warnings, verbose assertions, full build logs or duplicate command/SHA/duration metadata unless needed for the claim.
- On failure, expose actionable failing names/assertions and relevant error excerpts, grouping repetitions; retain temporary diagnostics only as needed for repair/recovery and expand on demand. Never hide distinct material failures, suppress errors, misreport coverage or truncate required proof.
- **Ordinary test evidence:** committed executable tests and necessary fixtures are the durable reproducible asset. Successful execution must actually be observed, but is transient; do not generate or retain separate passing logs, result JSON/Markdown, screenshots, evidence packages or duplicate summaries. Reuse existing CI/runner metadata or a minimal live checkpoint if needed; do not require a per-run receipt. Preserve independently required contractual, regulatory, production acceptance, security, financial, audit/replay and research records, or diagnostics necessary for unresolved recovery. Test source alone does not prove a specific run passed. Do not delete required existing records.
- For diffs, inspect impacted hunks and interfaces first; fetch surrounding context only on ambiguity. Avoid pasting full files or repeated complete tool outputs into coordinator/subagent prompts.

## 3. Load skills and hand off context progressively

- Honor [Progressive Skill Loading](progressive-skill-loading.md): load only skills whose entry conditions hold. Do not preload debugging, TDD, browser verification, branch finishing, or unrelated skills during initial plan activation merely because the plan mentions them.
- Carry a compact SHA-bound checkpoint (plan/goal, changed owners, completed evidence, open risks, next action). Link to prior source/evidence rather than reprinting skill bodies, full test logs or chronological narration.
- Delegate at the plan's review-unit boundary and supply exact plan/spec anchors, owned paths, snapshot SHA, task contract and expected verification. Request brief result + commit range + tests + blockers; read full subagent output only when a failure or consequential decision requires it. Avoid duplicate reviewers and separate fixers for every minor finding.

## 4. Verification and model effort remain risk-based

- Use the existing Verification Impact Analysis R0–R3: focused checks after local edits, real-component/native counterexamples early for high-risk lifecycle seams, a broad run when the assembled candidate requires it, and scoped post-fix reruns with exact unchanged-evidence justification.
- A saving obtained by skipping required verification, missing a blocking failure, or narrowing the user's goal is **not** efficiency improvement.
- If the harness actually supports choosing reasoning effort/model, prefer proportionate effort: routine mechanical edits need less; architecture, concurrency, unexplained faults and consequential review need more. Do not invent unsupported settings, silently change user-selected models, or sacrifice correctness to lower tokens.

### Adaptive engineering cascade (candidate; not yet behaviorally qualified)

Apply only when selecting or recovering a bounded engineering task with a materially useful choice of model, effort or context. Keep the goal, acceptance, required review independence, authorization and spend limits invariant; let the implementation path vary. Ordinary adequate single-model execution remains the default. This is decision guidance, not a mandatory routing layer, additional review, or fixed retry ladder.

- **Select:** use the current capable model or a native deterministic operator where sufficient. A lower-cost/effort model is a candidate for well-specified, mechanically checkable work only when the existing acceptance evidence can detect material misses and expected whole-loop cost justifies the attempt. Route complex, high-judgment, poorly checkable or consequential work directly to adequate capability. Do not override user pins or invent unsupported model/effort controls.
- **Observe:** use the existing plan's acceptance and required review evidence; prefer deterministic tests, actual artifacts and scoped inspection over a new model judge. The coordinator/evidence owner, not the worker's self-reported success or confidence, decides whether acceptance is met. Passing partial checks cannot waive remaining acceptance. No sufficiently discriminating verifier means no speculative weak-first cascade.
- **Recover:** classify the actual failure before changing models. Missing context, incorrect requirements, environment/tool failures and implementation defects are distinct from inadequate reasoning capability. When actionable evidence changes the next attempt, prefer resuming the appropriate agent with the prior diff/artifact, exact failed assertion or observed mismatch, relevant constraints, and a concrete next hypothesis; never blindly replay an unchanged failed attempt. Correct a plan/environment problem at its owner. Raise effort or switch to an available more capable/fresh-context agent when evidence indicates that capability or context is the limiting factor, or when an informed retry is unlikely to justify its total cost. Do not force a same-model retry when direct escalation is warranted.
- **Stop:** stop escalating when the applicable acceptance is satisfied, a binding limit is reached, no authorized productive path remains, or the next attempt has no materially changed hypothesis or evidence. Preserve unresolved failures and the outer goal; use the existing goal-preserving recovery and review-loop rules. A candidate that regresses must not replace better retained evidence merely because it is newer. Do not launch parallel competing candidates, new paid evaluations, or extra verifier calls without applicable authorization.

For a two-stage serial candidate, the illustrative expected cost is `C_first + C_verify + p_escalate * C_escalate`; compare against the cost of direct adequate execution at equivalent acceptance, including review, cache/context reconstruction, rework and wall time. Do not assume unknown escalation probabilities, transfer prices or savings across providers/tasks, or trade away required quality for cost. Use [Execution Economics](../../executing-plans/references/execution-economics.md) for matched measurement of total cost per verified outcome, including unsuccessful attempts and completion rate; unknown telemetry stays UNKNOWN. No new ledger or instrumentation prerequisite.

Research basis (hypothesis, not Codex qualification): [FrugalGPT](https://arxiv.org/abs/2305.05176), [A Unified Approach to Routing and Cascading for LLMs](https://proceedings.mlr.press/v267/dekoninck25a.html), and [agent-routing engineering experiments](https://github.com/oaustegard/claude-skills/blob/main/agent-routing/SKILL.md) (source blob `98293b590a547e3e6803f3a2cc946a6e878db53f`). The latter reports 30/39 same-model informed repairs versus 8/39 blind retries on a selected SWE-bench failure subset, with 34/39 informed stronger-model repairs; hidden-test feedback is an oracle unavailable in ordinary execution, and a full three-rung ladder was not measured. These observations motivate evidence-first recovery, not fixed model rankings, prices, effort levels or guaranteed savings.

## 5. Measure, don't presume savings

Use [Execution Economics](../../executing-plans/references/execution-economics.md) when measurement is requested/available. Distinguish generated output, uncached input, cache read/write, tool runtime and wall time. Compare next verified completion against the archived historical baseline only with scope and token-accounting comparability disclosed. No fabricated per-phase attribution or claimed percentage from an aggregate-only previous run.

## Behavioral checks

1. Ten routine successful tool calls: **zero obligatory user-visible narrated updates**; passing tests produce only a scoped summary, not separate retained evidence.
2. Multi-minute subagent wait: internal reconciliation without repeated status posts; a real blocker still reaches the user.
3. Failing broad test: concise actionable error, deeper temporary diagnostics only as needed, then scoped diagnosis/retest; preserve independently required records.
4. New lifecycle bug in an otherwise green task: record/recover and tell the user when it materially changes outcome, not after every fix attempt.
5. Final completion: concise, evidence-grounded, with no hidden failure and no unsupported speedup claim.
6. Cascade recovery: a missing-context or environment failure routes to the owning correction; a capability-limited failure may escalate directly. No blind retry, extra reviewer, unsupported model switch, or weakened acceptance.
7. Adequate direct execution, no discriminating verifier, user-pinned model, and exhausted budget: do not start an unjustified weak-first cascade. Record the actual terminal evidence and limits.
