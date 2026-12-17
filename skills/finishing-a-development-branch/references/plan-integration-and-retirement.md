# Plan integration and retirement

Executing an approved repository plan includes local integration and cleanup.
Successful plan completion requires local merge into `main` (or the integration
target required by the user/repository), verification of the merged result,
retention of required evidence, and retirement of the workflow-owned execution
worktree and branch. A passing isolated implementation is an intermediate state.
Apply this standing local authorization without asking for another integration
choice. It does not authorize push, publication, deployment, admission or activation.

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
on the intended target and required workspace cleanup actually occurred. An
exception remains visible with its originating instruction/policy and the exact
handoff achieved; never substitute it for the user's broader goal. Missing access,
mandatory review or unsafe cleanup follows the User Intervention Necessity Test.
Do not discard user-owned changes, unique evidence or externally managed worktrees.

## Early integration and minimum branch lifetime

Integrate independently acceptable increments into the authorized canonical target at the earliest safe opportunity, including during an active plan. Plan lifetime, branch lifetime and worktree lifetime are distinct. Do not defer integration solely until the outer goal or final release qualification is complete. Preserve target invariants, required review and repository integration authority; use existing supported inactive capability boundaries where appropriate. Never merge an incomplete atomic change, failed candidate or unqualified behavior that violates the target contract. Source integration does not grant push, publication, deployment, admission or activation authority.

At meaningful implementation checkpoints, identify any independently integrable increment and reconcile material target/dependency changes using native version control and affected verification. A clean merge is not proof of semantic compatibility. Reconcile shared governing-plan checkpoints with their actual owners, preserve concurrent work, and do not force-reset, force-push or silently overwrite another owner's changes. If isolation must continue, identify the concrete property, dependency or required review preventing integration in the existing plan; integrate when it is resolved. No fixed branch-age gate, extra approval or duplicate test campaign.

Before an expensive integration build or qualification, compose the required compatible increments and relevant current target changes into one coherent pinned candidate. Reuse unaffected artifacts and evidence; rebuild or requalify only affected components. Preserve a valid frozen acceptance candidate against unrelated target movement and reconcile it with the actual delivery target before completion. Early integration and stable acceptance baselines are complementary, not a mandate to chase every new commit.

When an owned execution worktree's isolation purpose ends, retire it and its workflow-owned branch where safe and authorized, even if the parent plan remains active. Preserve unique changes, required evidence, live consumers and child-repository pins; continue remaining authorized work in the appropriate existing checkout or a newly justified isolated workspace. Apply the retirement checks below. An integrated increment is not plan completion.

## Auxiliary workspace retirement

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
