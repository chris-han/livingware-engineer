# Execution Economics: Measured Costs, Checkpoints, and Comparable Outcomes

Use when the user wants a token-economy comparison, or when an implementation is large/cross-boundary enough that repeated discovery and reruns materially affect cost. Never add instrumentation gates that delay an ordinary low-risk task; use host/runner usage receipts when available and report absent fields as `UNKNOWN`, not zero.

## Stage checkpoint and context discipline

For long/resumable work, maintain a **compact current execution frontier** in the owning plan (prefer its top), refreshed at meaningful recovery or handoff boundaries. Use existing authoritative evidence and omit fields that do not affect resumption. The following is illustrative, not a mandatory schema:

```yaml
stage: W2
source_commit: exact_sha
requirements_basis: plan_or_spec_anchor
completed: [source_owner, contracts]
unresolved_risk: [race, stale_cache]
verified:
  - test_suite: exact_name
    commit: exact_sha
    result: pass|fail|not_run
next_discriminating_action: exact_step
reuse_evidence: [prior_verified_receipt_ids]
```

Carry only changed findings, source references and the next dependency-ready step into a resumed context; never preload whole prior chats, skill bodies, massive file dumps or duplicate test logs. Reopen raw evidence when SHA changes, confidence expires or a new causal question actually requires it. Do not delete authority records, suppress failures or replace real checks with summaries.

## Test economics without sacrificing correctness

- Apply Verification Impact Analysis (R0–R3). Fast deterministic checks and focused TDD on each local change; targeted boundary/integration tests as the production path grows.
- For a cross-boundary lifecycle/async change, test the highest-risk *real-component/native synthetic journey before first expensive integration* where feasible. Include identity transitions, cold/warm startup, cancellation, failure, success-empty, timeout and late success when relevant.
- At a reasonably frozen integrated candidate, run the planned broad suite **once** (or more when its actual impact requires it). After a narrow patch, rerun affected tests and boundary consumers; cite reusable unchanged-suite evidence by exact commit and assessed impact. Never reuse stale evidence for changed lines or affected seams.
- Do not classify necessary regression reruns as waste. When comparing costs, derive test scope, reason, duration, outcome and evidence reuse from existing test/runner records where available; no additional per-test ledger.
- A failed or flaky test needs diagnosis; a pass on unchanged base can qualify causality, but not silently convert an unresolved failure into a passing acceptance gate.

## Economy receipt: what to capture

When a cost comparison is requested, derive `task_id, plan_ref, baseline_id, model/version, effort, tool/harness version, repo SHA, scope/risk, goal/acceptance, start/end` from existing records. Derive stage metrics only when already available or materially useful to the requested comparison: `input_tokens, output_tokens, cache_read_tokens, cache_write_tokens, total_reported_tokens, token_definition, wall_seconds, tool_calls, repeated_same_sha_file_reads, test_invocations, native_fixture_setups, post_integration_rework_cycles`. Distinguish provider-billed input from cache reads and host-displayed total; do not sum overlapping fields or invent dollars without actual price/rate and usage. Keep sanitized aggregate receipts; do not persist secrets, private model reasoning, or raw private session transcripts merely to measure costs.

If telemetry cannot be collected automatically, reuse available end-of-run totals in the existing plan or requested report; unknown fields remain `UNKNOWN`. Do not introduce a mandatory receipt, instrumentation gate or new telemetry store. Do **not** claim exact token attribution from a stage history or a test-count table.

For distributed delivery, prioritize elapsed critical-path time to verified acceptance. Attribute observed dependency waits, coordination/context transfer, shared build/deployment cycles and rework separately from active work when existing logs support it; overlapping execution durations are not additive wall time. Compare ordinary delegation with sequential execution at equivalent acceptance, including the lead's integration cost. No new telemetry or reporting gate.

For small-file hashing, staging and install costs, use [expensive artifact preflight](expensive-artifact-preflight.md#measure-before-optimizing) only for the actual material gap. Report observed stage and same-clock overlap, CPU/I/O counters and cache-hit verification separately; do not add inclusive intervals or treat unknown as zero. Retain normal integrity and protected gates.

## Compare against a baseline

Historical reference: [Semantier Windows Provider-query-only baseline](../../../docs/engineering-economics/2026-11-07-windows-provider-query-only-baseline.md).

Use a before/after comparison **only after terminal evidence**, using the same accounting convention and a clearly stated task-comparability class. Measure:

- `total_tokens_to_verified_outcome` including planning and review when metered, versus separately reported implementation tokens where planning is not metered;
- `wall_minutes_to_verified_outcome`;
- `pre_activation_review_tokens / total_tokens` and material risks found;
- `post_integration_rework_cycles`, duplicate same-SHA full-file reads, avoidable test invocations and native setup repetitions;
- `real_native_acceptance`, regression coverage, remaining blockers and resulting scope.

For comparable outcomes only: `token_ratio = next_total / baseline_total`, `reduction_percent = (1 - token_ratio)*100`; similarly for elapsed time. Do not call a smaller task a gain without a matched scope. For unmatched tasks, report raw figures and risk/scope notes; no causality or efficiency percentage.

Keep the iteration verdict `IMPROVED | REGRESSED | INCONCLUSIVE | NOT_COMPARABLE` with evidence. A lower token count with missing acceptance is NOT an improvement. One subsequent task is a directional case study, not a statistically established improvement.
