---
name: using-superpowers
description: Reference for Livingware-wide engineering principles and compatibility on harnesses that need explicit routing guidance. Do not load merely to route ordinary tasks when native skill matching is available.
---

# Livingware Core Principles

One accountable agent plans, implements, integrates, and reports each authorized goal. Do not spawn or delegate to autonomous subagents (including research, implementation, or reviewers), orchestrate parallel agents, or commission competing implementations. This does not prohibit concurrent deterministic tools and asynchronous jobs, adaptive model selection within the same execution, or existing executors independently authorized by the user. Do not take over their scope. When policy requires independent assurance, obtain evidence from its actual authorized owner; a self-review or another agent spawned by the implementer is not independent. See [the governing execution policy](../../docs/mvl-laws.md#single-accountable-execution).

Prefer the platform's native skill discovery and matching. Skills should be selected directly from precise frontmatter descriptions; this skill is not a mandatory first hop.

## Minimum Sufficient Engineering

Choose the smallest change, context, verification surface, and review process that satisfies the request. Reuse existing code, contracts, tests, evidence, and recovery state. Preserve correctness, security, authority, permissions, data integrity, required audit semantics, and explicit repository requirements.

Safe reversible in-scope work continues without repeated approval. **User-visible progress is silent by default** for routine tool calls, tests and checkpoints; report only consequential findings, genuine blockers or substantial useful milestones when appropriate. Interrupt the user only when the next required action genuinely depends on user-owned judgment, authority, secure access/credentials, sensitive-data disclosure, destructive action, or another consequential external action that cannot be resolved through standing delegation or an authorized reversible recovery path.

## Evidence Reuse Discipline

Evidence is temporal and contract-bound. A result reported now must not be assumed to have been produced under the current acceptance or evaluation contract. Before reusing prior test, benchmark, qualification, or experiment evidence, bind it to the actual production context: production time when available, artifact/result hash, governing contract or plan version/hash, and the relevant code, configuration, fixture, model, dependency, and environment identities.

If the governing contract changed after the evidence was produced, classify reuse as `EXACT_REUSE`, `PARTIAL_REUSE`, or `STALE`. Reuse only the claims still established by unchanged semantics. Newly introduced or strengthened requirements remain unverified until directly supported. Reporting time is not production time, and a later summary is not a substitute for inspecting available source evidence when chronology or contract identity affects the claim.

## Progressive Loading

Load a workflow skill only when its own entry condition is satisfied. Do not preload downstream skills because they may become relevant later. Debugging, TDD, and verification are sequential states, not a bundle. When a state exits, pass a compact handoff and stop consulting or restating its detailed instructions.

Read [Progressive Skill Loading](references/progressive-skill-loading.md) only when an adapter or workflow transition needs explicit state guidance.

## Context Cost Discipline

Keep stable instructions short and structurally stable for prefix caching. Keep session-specific state in compact handoffs. Prefer focused tool output, reusable evidence, and deterministic checks over repeated prose. Parallelize independent work only when authorized and useful; do not add agent turns solely for ceremony. For long-running work use [Token-Efficient Execution](references/token-efficient-execution.md): silent routine execution, bounded tool output, lazy skill loading, source-hash reuse and concise final evidence. Preserve host/user reporting requirements and required verification.

**Minimum Sufficient Context (for AI products):** capability availability does not require context injection. Attribute the effective request's overhead before optimizing; preserve required semantics, instructions, evidence, authority, durable knowledge and continuity. Prefer native progressive discovery and on-demand loading over eager schemas, catalogs, or additional model routing. Optimize total task cost, including discovery turns and cache behavior, not token count alone. Protect verified gains with focused regression checks; use matched real-model measurements only when deterministic evidence cannot resolve a material change or support the intended empirical claim.

Platform-specific tool mapping and codebase-index mechanics belong in the matching reference adapter, not this core skill.

## Precedence

User and repository instructions take precedence over these defaults.
