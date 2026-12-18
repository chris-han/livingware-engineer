# Livingware Engineer — Repository Instructions

Livingware Engineer optimizes for trustworthy software with the least total work. This file owns repository-wide constraints. Keep workflow steps, examples and platform mechanics in their owning skills or shared contracts; link to them instead of copying them here.

## Repository-wide constraints

- **Execution authority:** Apply [single accountable execution](docs/mvl-laws.md#single-accountable-execution). No autonomous subagent dispatch or agent orchestration. Preserve user-authorized independent executors and genuinely independent assurance.

- **Minimum sufficient change.** Close the current user-visible or contract-visible need. Prefer existing code/contracts, native capabilities and suitable mature dependencies before custom code. New abstractions, fallbacks, tests, process and documentation need a binding requirement or credible failure mechanism, material consequence and current consumer. Assess total delivery and maintenance cost; credible security threats need not have been exploited.
- **Preserve authority and boundaries.** Honor explicit user/repository requirements and preserve user-owned changes, correctness, architecture, safety/security, data integrity and required product/runtime audit. Apply standing delegation before stopping. Continue with a safe reversible in-scope action unless a nondelegable input is missing; identify that input, why a reversible default is insufficient and the material consequence.
- **Responsibility-centric execution.** [One accountable lead per integrated goal](docs/mvl-laws.md#responsibility-centric-distributed-execution); delegate cohesive work packages within actual authority/resource limits and coordinate shared mutations. Optimize time to verified outcome, not agent count or procedure count. No per-child plan or duplicate approval.
- **One authoritative owner.** Link or derive secondary representations; do not create parallel ledgers, reports or intent artifacts. After diagnosis, keep implementation defects with their fix/regression; change contracts only when wrong or ambiguous, and reopen requirements, architecture or value hypotheses only when evidence changes them. No incident report by default.
- **Evidence must support the claim.** Verify the assembled path through real internal components; substitute only genuine external or nondeterministic boundaries. Distinguish observed results from replay, simulation, inference and assumptions. Bind reused evidence to its production context and applicable contract; new or strengthened requirements remain unverified without support.
- **Proportionate assurance and retention.** Use affected verification and a quick diff scan; architectural and high-risk changes follow [code review](skills/requesting-code-review/SKILL.md#review-levels). Reuse valid evidence without phase-only reruns. Preserve durable state only for binding requirements or unresolved recovery/decision needs. Do not retain routine passing logs, screenshots or narration as separate artifacts.
- **Framework learning requires explicit human initiation.** Behavioral evals and shared workflow-learning runs are opt-in maintenance, never autonomous execution or default CI gates. Follow [budgeted behavioral learning](skills/skill-review/references/budgeted-behavioral-learning.md); attribute failures and change the smallest owning layer. Ordinary defect repair remains within existing authorization.

## Workflow ownership

Use native task-sensitive skill discovery. Let the selected skill own its workflow and load references only for the current state; do not require a second meta-router or preload the skill catalog.

- Requirements work follows [the shared requirements contract](skills/requirements-clarification/references/requirements-workflow.md); domain skills retain domain authority.
- Substantive research must use [research methodology](skills/research-methodology/SKILL.md). Consume applicable prior results before material choices; use its existing engineering handoff. Project requirements remain authoritative, and research conclusions grant no execution authority.
- Develop, test and debug through the equivalent local server before container qualification, under [native-first, container-late development](docs/verification-impact-analysis-v1.md#development-before-container-integration). The contract owns container-specific exceptions and remaining target acceptance.
- Material architecture changes follow [Architecture Delta](docs/architecture-delta-principle.md), including decision recording, verification changes and development cost.
- Browser work follows [browser selection and lifecycle](skills/test-driven-development/remote-cdp-browser-lifecycle.md); shared-source Windows builds follow [source/build isolation](skills/using-git-worktrees/references/windows-source-and-build.md). Concrete host paths and release procedures belong to the consuming project.
- Skill/runtime architecture and failure attribution belong to [the runtime architecture contract](docs/skill-runtime-architecture.md).

## Repository boundaries

This is a zero-dependency plugin; dependency exceptions and contribution eligibility belong to [CONTRIBUTING.md](CONTRIBUTING.md). Before preparing a PR or harness contribution, read it and the PR template; their human-review and target-branch requirements remain binding.
