---
name: test-driven-development
description: Use when implementing an authorized behavior change, a bug fix with established diagnosis, or a behavior-preserving refactor. Do not use for unresolved root-cause investigation or final completion claims.
---

# Test-Driven Development

## Lifecycle

Entry: intended changed behavior or the preservation contract is defined well enough to implement.
Exit: focused behavior evidence is green and the implementation is ready for any broader completion/integration claim.
Do not retain debugging instructions after diagnosis is established, and do not preload final verification while implementation is active.

## Test Triage

Apply [development vs production release gates](../../docs/mvl-laws.md#development-and-production-release-are-different-gates): use the shortest real authorized DEV/TEST path without requiring production-only publisher, release signing or marketplace qualification. Preserve actual security, data isolation, authority and genuine DEV requirements; no fabricated signature or bypass. Select the cheapest discriminating check for the current uncertainty and impact. Before writing or running tests, identify the current behavior contract, relevant production path and failure the check can detect.

- Unresolved diagnosis or implementation approach: use bounded disposable probes/trials; do not write permanent tests for abandoned hypotheses or obsolete paths. Once a correction works, retain only necessary regression coverage for the demonstrated correct behavior.
- Clear new/changed behavior or reproducible defect: prefer one focused failing behavioral test/reproducer first when cheaper. If exploration already produced a working fix, keep it; add or reuse a focused regression and establish that it rejects the original defect or missing behavior with a proportionate negative control. Never invent a RED result or rebuild costly historical environments just for ceremony; disclose any material verification gap.
- Superseded behavior: establish the authorized new contract independently of the implementation, update stale expectations before running them, and preserve still-valid constraints. Retire code, dedicated tests, fixtures and CI references for confirmed retired behavior; do not test or preserve legacy compatibility without a current requirement. Never change a valid oracle merely to obtain green.
- Behavior-preserving refactor: reuse adequate passing characterization/regression coverage before and after; do not change expected behavior or manufacture a failing test.
- Existing adequate coverage or low-risk change: reuse the relevant test or direct inspection rather than adding duplicate tests. Required security, integrity, real-component and user acceptance checks remain binding.

## Verification-first refactoring

For an authorized material refactor or mechanism/requirement change, follow [Verification-First Refactoring](../../docs/architecture-delta-principle.md#verification-first-refactoring) and the plan's verification delta. Before corresponding production edits, update affected executable tests and acceptance contracts (including fixtures, smoke/UAT and release/operator gates) that encode superseded assumptions. Define intended behavior independently; preserve invariant tests and valid negative controls. Establish a discriminating RED for clear changed behavior when proportionate; a pure behavior-preserving refactor uses unchanged passing coverage, not artificial failures. Do not defer obsolete gate removal until final acceptance or patch implementation to satisfy an unauthorized historical assumption. Unresolved diagnosis still uses disposable trials and regression coverage only for the successful fix. If an executable check depends on not-yet-created implementation, specify its target expectation first and complete the smallest executable check alongside the corresponding change. Never weaken a binding requirement merely to make the test pass.

## Core Contract

Tests should assert real behavior. Mock only true external/nondeterministic boundaries when necessary. Do not use an internal mock as evidence that an architectural path exists.

For architectural changes, at least one completion path must exercise changed in-repo production components through real wiring. For frontend/UI changes, completion requires the affected real-browser behavior/render evidence appropriate to the change.

## Tool Economy

Use the existing documented runner and quiet/failure-only modes. Pass/skip summary and exit status suffice on success; inspect only actionable failure diagnostics on demand. Retain executable tests and necessary fixtures, not routine successful execution artifacts. Follow [Token-Efficient Execution](../using-superpowers/references/token-efficient-execution.md#2-keep-tool-output-bounded-and-falsifiable) and stop when sufficient verification is green.

For a bounded change with known files and diagnosis, read those files and run the focused test directly. Do not enumerate repositories, build a code graph, inspect whole-workspace impact, or load browser/integration procedures unless the observed impact radius requires them.

Use relationship-aware discovery only when callers, downstream consumers, wiring, persistence, trust boundaries, or user paths are genuinely uncertain. Keep search/result limits tight and prefer existing focused tests over broad suites during the RED/GREEN loop.

## Progressive Disclosure

Load details only when triggered:

- `writing-good-tests.md` when test design, mocking, or oracle quality is nontrivial.
- `impact-radius-testing.md` when integration/E2E scope is uncertain.
- `remote-cdp-browser-lifecycle.md` only for frontend/browser evidence.
- `references/detailed-playbook.md` only when the compact contract is insufficient for a complex/high-risk implementation.

After focused implementation evidence is green, leave this workflow. Load verification only when the user or task actually requires a correctness/completion/integration/merge/release claim. A concise implementation-result report is not by itself a completion claim and should not trigger verification.
