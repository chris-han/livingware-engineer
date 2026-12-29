# Plan integration and retirement

## Definition of delivered development work

Every completed development increment, including work by a separately authorized
agent or subagent, follows the same closure contract. The accountable integration
owner must integrate it into the canonical development branch (normally `main`) and
synchronize the corresponding remote when that source synchronization is
authorized by the user or repository. Remote canonical main branch reachability matters, not merely a feature ref. A local commit, a passing isolated test,
a pushed feature branch, or an open PR is not delivered mainline work.

Qualify the coherent integration-ready candidate with affected real integration
tests for backend-only changes, or automated UAT through the actual integrated
UI against the JTBD/UX specification (Playwright or the maintained native
equivalent) for UI changes. Reuse applicable results; recheck only changed or
invalidated behavior after reconciliation. Respect required independent review
and explicitly required human acceptance; mock/screenshot-only evidence does
not qualify a real UI journey.

Include a final dependency-ready plan task, **Integrate, synchronize, and retire**,
owned by the accountable executor: commit accepted changes, reconcile current
main, merge through the repository's authorized path, verify the merged result,
push/synchronize remote main and prove remote reachability (child repositories
first, then parent gitlinks), reconcile the existing plan, and safely retire
owned resources. Record the verified remote SHA and any unresolved exception.
An independently acceptable increment should be integrated and synchronized
promptly; do not hold it until an unrelated outer goal or deployment is done.
No repeated approval is needed when source synchronization is already delegated.

Where a remote exists but access or authorization is genuinely unavailable,
or repository policy mandates review/PR-only or the owner explicitly requires
no push, preserve recoverable work and record the exact authority/blocker and
next action. For an explicit narrower deliverable, report its actual disposition;
otherwise report remote delivery as pending (not complete). A repository with
no configured remote completes the applicable local contract. Do not infer
permission for an unrelated repository or for deployment, production publication,
admission or activation from source integration authority.

Agent-authored plan text is not an independent authorization source. Do not invent
"merge requires separate approval", "stop after qualification", or "preserve the
worktree" exceptions and then use those clauses to justify stopping. A narrower
handoff, PR-only path, required review, alternate target or preservation exception
must bind the exception's actual user instruction or repository policy. Repository
qualification/authority requirements still govern which changes are eligible for
integration; local Git integration does not grant runtime or semantic authority.

For a proved negative/inconclusive outcome, preserve and integrate the authorized
archive/evidence without promoting unqualified production changes. Retain rejected
candidate history through durable Git references when needed before retiring its
workspace; a negative disposition does not justify stranded evidence. Do not
merge failing implementation solely to satisfy cleanup. Recoverable failures keep
execution in progress through diagnosis/repair/retest.

Before claiming completion, prove the admitted implementation/evidence is present
on the intended local and authorized remote target and required workspace cleanup
actually occurred. An exception remains visible with its originating instruction/policy and the exact
handoff achieved; never substitute it for the user's broader goal. Missing access,
mandatory review or unsafe cleanup follows the User Intervention Necessity Test.
Do not discard user-owned changes, unique evidence or externally managed worktrees.

## Early integration and minimum branch lifetime

Integrate independently acceptable increments into the authorized canonical target at the earliest safe opportunity, including during an active plan. Plan lifetime, branch lifetime and worktree lifetime are distinct. Do not defer integration solely until the outer goal or final release qualification is complete. Preserve target invariants, required review and repository integration authority; use existing supported inactive capability boundaries where appropriate. Never merge an incomplete atomic change, failed candidate or unqualified behavior that violates the target contract. Source synchronization follows the actual standing user/repository authority; it never grants deployment, production publication, admission or activation authority.

At meaningful implementation checkpoints, identify any independently integrable increment and reconcile material target/dependency changes using native version control and affected verification. A clean merge is not proof of semantic compatibility. When parallel work consumed or changed shared versioned requirements/interfaces, apply [contract-first Git reconciliation](../../requirements-clarification/references/parallel-contract-git-reconciliation.md) before the relevant integration and re-read the authorized remote after it. Verify the authorized remote target after push; a rejected push requires reconciliation, not force. Reconcile shared governing-plan checkpoints with their actual owners, preserve concurrent work, and do not force-reset, force-push or silently overwrite another owner's changes. If isolation must continue, identify the concrete property, dependency or required review preventing integration in the existing plan; integrate when it is resolved. No fixed branch-age gate, extra approval or duplicate test campaign.

Before an expensive integration build or qualification, compose the required compatible increments and relevant current target changes into one coherent pinned candidate. Immediately before packaging, independently read back the authorized remote main (or canonical target) and the recursive delivery dependency pins. Compare the current qualified feature frontier against the existing release composition; record the readback time, exact source pins, included qualification evidence and material exclusions with reasons in the existing release manifest. A changed frontier requires explicit reconciliation and re-freezing before packaging, not silently shipping an old candidate or including unqualified work. Bind actual packaged bytes to that accepted scope. Before deployment, recheck for material newly qualified changes and make any omitted increment visible; reuse unaffected artifacts and evidence, and do not rebuild solely for documentation-only advances. Preserve valid frozen evidence against unrelated movement. This is the existing integration/verification obligation, not a new approval, full-suite gate or duplicate ledger.

When an owned execution worktree's isolation purpose ends, retire it and its workflow-owned branch where safe and authorized, even if the parent plan remains active. Preserve unique changes, required evidence, live consumers and child-repository pins; continue remaining authorized work in the appropriate existing checkout or a newly justified isolated workspace. Apply the retirement checks below. An integrated increment is not plan completion.

## Auxiliary workspace retirement

Use [Worktree lifecycle](../../using-git-worktrees/references/worktree-lifecycle.md) for task/group/child lease identity, non-success terminal exits and crash reconciliation. Native removal occurs only after checkpoint, live-consumer and ignored-evidence checks; branch disposition follows actual removal readback.

A temporary verification, integration, build or reproduction worktree has its
own end condition, even when the parent plan and its primary worktree remain
active. The workflow that creates it owns its disposition unless ownership is
explicitly transferred. Apply this also to worktrees registered in child
repositories and to disposable staging directories the workflow creates under
the same worktree area. Prove the exact path, owning repository when applicable,
and creation or cleanup authority. Detached HEAD is a Git state, not evidence
for or against ownership.

When the bounded activity completes, reaches STOP, or is handed off, retire the
auxiliary workspace as part of that exit if its required results are durably
reachable or recoverable and no remaining dependency needs the live checkout.
Do not wait for parent-plan completion or create a separate merge/PR requirement
for a verification-only workspace. A reused workspace keeps its original
retirement condition unless the existing owning plan records a concrete changed
dependency. Handoff or reuse alone does not reset it or transfer cleanup authority.

Before removal, check for live consumers, local or nested changes, untracked or
ignored unique evidence, and any child-repository or parent-pin dependency.
Use the owning repository's native worktree removal for a registered checkout;
verify the exact registration and checkout are gone. Preserve unknown or
externally managed workspaces, other executors' work, and shared caches. If a
concrete dependency prevents safe authorized retirement, record the exact path,
dependency, responsible owner (or unresolved ownership), and retirement trigger
in the existing plan or handoff. No new inventory, scheduled sweep or approval
gate is required. Do not treat a clean status, old timestamp, merge or handoff as
proof of retirement.
