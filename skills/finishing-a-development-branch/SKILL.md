---
name: finishing-a-development-branch
description: Use when verified implementation is ready for an integration decision, or when a bounded activity ends and its temporary workspace needs disposition.
---

# Finishing a Development Branch

## Overview

**Core principle:** Verify → Integrate → Verify target → Synchronize authorized remote → Verify remote → Retire workspace.

For delegated packages, the accountable lead owns coherent source integration, required final acceptance, authorized remote synchronization and safe retirement. A child returns its verified diff/commit and material concerns; no separate release or completion ceremony unless required by an independent authority. Retire child workspaces when their owned purpose ends and recovery/live dependencies are protected.

For an auxiliary workspace whose bounded activity has reached completion, STOP or handoff, apply [auxiliary workspace retirement](references/plan-integration-and-retirement.md#auxiliary-workspace-retirement) directly. Do not enter a branch-integration menu or repeat tests solely to retire a verification workspace.

## Step 1: Verify Tests

Use [verification-before-completion](../verification-before-completion/SKILL.md) to check the integration claim and reuse applicable evidence. Verify the required integration or release scope; reuse inspected passing results for unchanged relevant state. Run the full suite only when repository policy or demonstrated impact requires it. Unresolved required behavior or load-bearing review findings prevent claiming completion.

**If required checks fail or remain unverified**, diagnose/repair within scope and preserve state meanwhile; do not present the implementation as complete. A proved negative plan outcome instead follows the evidence-only integration path in the shared policy referenced below:

```
Tests failing (<N> failures). Must fix before completing:

[Show failures]
```

**If tests pass:** continue to Step 2.

## Step 2: Detect Environment

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
# Capture now, while still inside the workspace — Step 5 changes directory
# before cleanup (Step 6) needs this value
WORKTREE_PATH=$(git rev-parse --show-toplevel)
```

Also establish cleanup provenance now from the actual workspace-creation record
or explicit user authorization. Record `created by this workflow`, `cleanup
authorized for this exact path`, or `unknown`; never derive it from the directory
name.

This determines applicable integration and cleanup paths, not a required user-facing menu. A normal repository has no separate worktree to retire. A named or detached worktree requires creation ownership or explicit cleanup authorization (Step 6); detached auxiliary work uses the auxiliary retirement path.

## Worktree closure preflight

If this branch/worktree is bound to an authoritative plan, load that binding before choosing or executing the integration action. Prefer plan-declared values over guesses:

```text
execution_worktree
execution_branch
execution_base_branch / integration target
execution_commit
worktree_created_by
worktree_cleanup_authorized
worktree_state
```

Verify that the current worktree path and branch match the plan. If they do not, stop the branch-completion workflow and repair the binding; do not merge a different branch merely because it contains similar changes.

For plan execution, use the default integration-and-retirement path in [Plan integration and retirement](references/plan-integration-and-retirement.md). Apply user/repository integration requirements and proceed through canonical merge, verification, authorized remote synchronization and cleanup without a menu. A plan-authored restriction is binding only when its actual user/repository source is recorded. For other work, honor the delegated action; Step 4 resolves only genuinely missing integration authority.

Apply [Worktree lifecycle](../using-git-worktrees/references/worktree-lifecycle.md) to every task terminal outcome (including abort, cancel, failure or handoff) and crash reconciliation. Retire only after exact owner, checkpoint, live-consumer, lock, ignored evidence and child-lease checks.

Before merge/PR/discard actions, ensure every load-bearing artifact is committed or preserved in its existing authorized durable evidence owner with verified readback. A clean working tree is required for merge/retirement; unpreserved evidence is not recoverable closure.

If `execution_commit` exists, treat it as the minimum frozen snapshot that must survive integration. Later commits may add fixes or metadata, but closure must prove that the frozen snapshot is an ancestor of the integrated target.


## Step 3: Determine Base Branch

Determine the authorized integration target from the plan, repository policy, explicit conversation direction and actual Git ancestry/upstream; a fork point alone is not release authority. Resolve an ambiguous target from these sources first. Ask only if multiple materially different authorized destinations remain and no safe delegated choice exists. Never silently merge into an assumed base.

## Step 4: Honor the Integration Decision

For plan execution, proceed with the default canonical integration, authorized remote synchronization and retirement action, or the narrower action explicitly required by the user/repository. Do not stop at branch preservation merely because an agent wrote it into the plan.

For non-plan work, use the same authority test. If the user/repository has settled the action and target, proceed within scope; otherwise ask only the unresolved integration decision using applicable options: canonical/local integration, PR, or preserve pending genuine authority. A detached HEAD may need a named branch before the supported PR path. Do not present an inapplicable option, offer discard speculatively, or impose a fixed menu. Explicit destructive discard retains its separate confirmation below.

## Step 5: Execute Choice

### Option 1: Merge Locally

```bash
# Get main repo root for CWD safety
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"

# Merge first — verify success before removing anything
git checkout <base-branch>
# Inspect the already authorized, clean integration checkout; fetch the known
# target remote, reconcile its actual upstream/divergence without overwriting
# user work, then integrate the intended branch under repository policy.
git merge <feature-branch>

# Verify the merged state under verification-before-completion.
# Rerun affected checks when merge changes invalidate prior results.
<required verification command, if invalidated>
```

If tests fail on the merged result: stop, leave the worktree and branch in
place, and investigate — nothing has been pushed, so the merge is local
and recoverable.

#### Prove integration reachability

Before cleanup, prove that the intended work is actually present on the integration target:

```bash
# Frozen execution/evidence snapshot from the plan, when present
git merge-base --is-ancestor <execution-commit> <base-branch>

# Feature head should also be reachable unless repository policy intentionally
# uses a squash/rebase workflow. For squash/rebase, bind and verify the resulting
# integrated commit explicitly instead of using ancestry as a false requirement.
git merge-base --is-ancestor <feature-head> <base-branch>
```

For squash/rebase integration, record the resulting integrated commit in the
authoritative plan and verify the resulting tree/evidence against the frozen
snapshot. Never declare closure merely because a PR/merge command returned
success.

#### Submodule / parent-repository closure

If this branch belongs to a git submodule, local merge inside the submodule is
only the first half of integration:

```text
merge + verify submodule branch
    ->
checkout intended parent-repository integration workspace
    ->
update parent submodule pointer to the merged submodule commit
    ->
verify parent diff and affected parent checks
    ->
commit/merge the parent pointer update
```

Synchronize and verify the child repository's authorized remote first, then commit the correct parent gitlink and synchronize its authorized remote. Do not remove the submodule worktree while the parent still points at the old
commit. A merged submodule branch with an uncommitted or unmerged parent pointer
is `INTEGRATION_INCOMPLETE`.

#### Reconcile the authoritative plan

When the current plan owns the worktree lifecycle metadata and remains editable
on the integration target, update it before retirement:

```yaml
worktree_state: MERGED
integrated_branch: <base-branch>
integrated_commit: <verified integrated commit>
```

Do not overwrite a historical `execution_commit`; it records the frozen
execution/evidence snapshot. `integrated_commit` records where that snapshot
landed.

#### Synchronize and verify the authorized remote

After merged-result acceptance and plan reconciliation, push/synchronize the
canonical integration target through its authorized remote (normally GitHub
main). Fetch the remote and prove the accepted commit/tree is reachable from
that remote target, including required child/parent pins. A rejected push or
required PR/review means reconcile or wait for that concrete dependency; do
not force-push or treat a feature-branch push as remote main integration. A
local-only explicit restriction or genuinely unavailable remote/access leaves
remote delivery pending unless the repository has no remote. A deployment
or release is a separate action. Use the [shared closure contract](references/plan-integration-and-retirement.md).

Once the merged result, local and applicable remote reachability proof,
parent/submodule closure and plan reconciliation are green: clean up the
owned worktree (Step 6). Only after exact absence readback, verified integration,
explicit branch retention policy allowing deletion, and no other checkout or
consumer of the owned ref, may you delete that branch:

```bash
git branch -d <feature-branch>
```

### Option 2: Push and Create PR

```bash
git push -u origin <feature-branch>
# From a detached HEAD, name the new branch on the remote:
# git push origin HEAD:refs/heads/<new-branch>
```

Then create the pull/merge request against <base-branch> with the forge's
tooling — its CLI if one is available, or the creation URL most forges
print when you push — following the repo's PR template and conventions if
present, and report the URL to your human partner.

Keep the worktree — your human partner iterates on PR feedback there.

### Option 3: Keep As-Is

Report: "Keeping branch <name>. Worktree preserved at <path>."

### If your human partner asks to discard the work

This path exists only as a response to an explicit request to throw the
work away. Confirm first:

```
This will abandon the work without integrating it:
- Branch <name> and commits <commit-list> will be preserved if unmerged
- Worktree at <path> will be removed only after safe checkpoint and owner preflight

Type 'discard' to confirm.
```

Wait for that exact confirmation. When it arrives:

```bash
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"
```

Then apply Step 6 and preserve the branch/ref if unmerged. Ordinary `git branch -d` is eligible only after verified integration and no other checkout/consumer. Routine retirement never force-deletes a branch.

## Step 6: Cleanup Workspace

For auxiliary workspaces, use the separate retirement path above. Retire an owned branch workspace only after required integration or a proved terminal checkpoint and authorized nonintegration disposition; a pending PR/preserved branch retains its workspace while still needed. Worktree removal must run from outside the worktree; use the exact captured `GIT_DIR`/`GIT_COMMON`/`WORKTREE_PATH` values.

**If `GIT_DIR == GIT_COMMON`:** Normal repo, no worktree to clean up. Done.

Clean up only when this session/workflow actually created the exact worktree, or
your human partner explicitly authorized cleanup of that exact path. Directory
placement under `.worktrees/` or `worktrees/` is not ownership evidence. Confirm
the captured path still names the registered worktree and all [terminal preflight facts](../using-git-worktrees/references/worktree-lifecycle.md#preflight--remove--verify) before removal, including ignored evidence and live leases. When using
codebase-memory, capture its exact root/project mapping now for the index-cleanup
subsection below:

```bash
git worktree list --porcelain
git worktree remove "$WORKTREE_PATH"
```

**If creation ownership is unknown and cleanup was not explicitly authorized:**
preserve the worktree and report its path. If the host environment owns it, use a
workspace-exit tool when available; do not infer permission to delete it.

**If removal is refused** (`contains modified or untracked files`): the
worktree may hold unique files — inspect and preserve them. Never `--force` on your own initiative or as a routine retirement operation. Resolve known owned disposable or safely preservable outputs under existing authority; if a unique or ambiguously owned artifact needs a nondelegable disposition, show what is at stake and ask:

```bash
git -C "$WORKTREE_PATH" status --porcelain -uall
```

```
Worktree removal refused — these files were never committed:

<file list>

1. Commit them to <branch> before cleanup
2. Preserve at the authorized durable evidence location with verified readback
3. Dispose of the explicitly identified owned disposable files only if separately authorized

Which?
```

Carry out the choice, then remove the worktree.

### Prove retirement

After authorized removal, verify all of the following before reporting the worktree closed:

```bash
git worktree list --porcelain
test ! -d "$WORKTREE_PATH"
```

- the removed path is no longer registered as a worktree;
- the removed path no longer exists as an active checkout;
- the feature branch has no unmerged load-bearing commits relative to the intended integration target, or the unmerged checkpoint and required evidence remain durably reachable in an explicitly retained ref;
- any required parent/submodule pointer update is integrated;
- the authoritative plan's worktree state is reconciled on the surviving integration branch when that plan owns the lifecycle metadata.

When the plan owns lifecycle state, the final merged/retired form should distinguish integration from cleanup, for example:

```yaml
worktree_state: RETIRED
integrated_branch: <base-branch>
integrated_commit: <verified integrated commit>
retired_worktree: <former absolute path>
```

A deleted directory without required local and remote merge reachability is not closure. A merged commit with a still-active abandoned worktree is not retirement.

### Remove the Deleted Worktree's Graph Index

When codebase-memory MCP is available, capture the exact worktree-root/project mapping from `list_projects` before removal. Only after authorized worktree removal succeeds, confirm the captured path is no longer a registered worktree and has not reappeared. Recheck that the same project still maps to that exact root, then call `delete_project` for that project and verify its absence with `list_projects`.

Never delete main's index, an index shared with another checkout, or an ambiguously owned project. A missing path, temporary access failure, disconnected session, commit, or push is not proof of authorized worktree removal. Failed/refused removal means preserve the index. If the tool is unavailable or cleanup fails, report pending index cleanup; do not delete cache files manually. For Codex tool filtering, use the [optional graph indexing](../using-superpowers/references/codex-tools.md#optional-graph-indexing). No worktree removal means no index cleanup.

## Quick Reference

| Option | Merge | Push | Keep Worktree | Cleanup Branch |
|--------|-------|------|---------------|----------------|
| 1. Merge locally (explicit local-only) | yes | - | - | yes, if safe |
| 2. Create PR | - | yes | yes | - |
| 3. Keep as-is | - | - | yes | - |
| Discard (explicit request only) | - | - | - | preserve unmerged; normal delete only when safe |

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Tests passed earlier this session" | Inspect the result and relevant state under verification-before-completion; reuse if valid, rerun affected checks if invalidated. |
| "The plan says preserve, so I can finish here" | Agent-authored text cannot create an exception. Apply the default plan closure or cite the actual user/repository instruction. |
| "They obviously want it merged" | Apply the authorized canonical integration and remote synchronization contract. Do not invent either push authority or an approval checkpoint. |
| "They seem done with this feature — I'll offer to discard it" | Discard happens only under the explicit destructive-action confirmation; it is not a routine integration alternative. |
| "'Yeah, get rid of it' counts as confirmation" | Only the typed word `discard` authorizes explicit abandonment; unique work is checkpointed and routine retirement does not force deletion. |
| "The PR is up, so the worktree is clutter now" | PR feedback gets fixed in that worktree. It stays until the work lands. |
| "This worktree is under `.worktrees/`, so we own it" | Directory names do not establish creation ownership. Preserve it unless this workflow created it or your human partner authorized cleanup of the exact path. |
| "Removal refused — `--force` is just finishing the cleanup" | The refusal means files exist only in that worktree. `--force` can destroy them permanently. Preserve them and resolve the specific ownership/evidence problem; never force removal. |
| "The merged-result failure is probably flaky" | A failing merged result stops that affected delivery. Branch and worktree stay put while you investigate; independent authorized work can continue. |
| "The base branch is obviously main" | Confirm the fork point or ask. Merging into the wrong base is expensive to undo. |
| "The push was rejected — force-push will fix it" | A rejected push means the remote moved. Investigate; force-push only on your human partner's explicit request. |
