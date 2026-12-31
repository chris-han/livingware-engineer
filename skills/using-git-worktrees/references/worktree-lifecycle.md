# Worktree lifecycle — owner-bound retirement and reconciliation

Use this existing worktree lifecycle contract at selection, checkpoint/handoff,
and terminal disposition; not on every command. The plan, task/Operations owner
or its existing acknowledged coordination channel owns the lease. No separate
inventory, database, status file, periodic sweep or orchestration framework.

## Bind the resource before writing

Record the existing `execution_worktree`, `execution_branch`, `execution_base_branch`,
`worktree_base_commit`, `execution_commit`, `worktree_created_by`,
`worktree_cleanup_authorized` and `worktree_state` in the authoritative owner.
For delegated or multi-repository work also bind the task reference, accountable
execution/cleanup owner and integration group (mission/lane concept, not one
worktree per subtask), canonical repository root, canonical common Git directory,
exact registered worktree root, parent commit and child gitlink pins. Bind child
leases separately to the same group, with the actual child repository/common
directory, path, owner, expected parent/child snapshot and retirement condition.
Use native Git paths resolved on the target filesystem; drive-letter or symlink
aliases, branch names, directory placement and timestamps are not identity.
An existing integrated task may continue using its owned checkout; a new
workspace is warranted only by the current isolation policy.

At entry and before a destructive transition, obtain current `git worktree list
--porcelain -z`, `git rev-parse --show-toplevel`, `--git-common-dir`, actual HEAD,
branch/detached state, expected base and pins and status. Verify paths, registration,
ownership and live owner lease. Record facts in the existing owner's checkpoint;
do not infer a lease from a missing process. Stop overlapping mutations only,
preserve the last durable atomic receipt, and transfer the exact lease with explicit
recipient acceptance before a handoff. Other work may continue. Coordination
fallback, when defined by the project, is receipt only, never authority.


## Git-first source handoff

For a planned source handoff between execution owners or hosts, the sender first
freezes the exact intended source (including reviewed uncommitted/untracked source,
parent and child pins) as ordinary Git commits. Push the checkpoint to the correct
authorized remote and verify actual remote ref/commit reachability; independently
acceptable increments merge/synchronize the canonical target promptly, while
incomplete or review-only work may remain on an exact authorized remote topic/PR
branch. Neither a failing candidate nor data outside source-transfer authority
belongs in main or an unauthorized remote merely to complete the handoff.

The recipient fetches the actual remote checkpoint, verifies exact commit/tree,
relevant preimages and child pins, and explicitly accepts the scoped mutation
lease. Only then declare the planned source delivery and ownership transfer complete
or retire the sender.
A local commit, ZIP/archive/Library copy, message ACK or successful file transfer
is not remote delivery. Use a normal Git push/fetch and readback, not force or
a duplicate approval ceremony. If remote access or transfer authority is genuinely
unavailable, or policy prohibits the needed push, preserve a verified local Git
bundle/ref with precise source identity and blocker; an authorized recipient may
continue from that qualified custody, but record `REMOTE_DELIVERY_PENDING` (or
the expressly authorized local-only retained disposition), retain the sender's
recoverable source without concurrent mutation, and identify the exact
remote-delivery/retirement trigger.
Do not hold independent DEV work for release-only qualification, invent authority
or disclose protected data. An evidence-only temporary verification/staging
workspace, with no implementation source handoff, needs only its actual durable
evidence and accepted custody; do not require a source push, merge or PR for it.

## Terminal dispositions and crash reconciliation

Separate task outcome from integration, lease and workspace state. A task can
succeed, abort, cancel, fail terminally, retire, or hand off; recoverable failure
is still active. A task completion message, PR, merge, branch age, absence from
a process list or timestamp does not prove a worktree retired. For an already
retired lease, recheck exact registration and path absence; never recreate it
just to clean it. For every terminal disposition, use the same closure sequence:

| Observed disposition | Next action |
|---|---|
| Active, unknown owner/status, pending review, live consumer or lock | HOLD or explicitly PRESERVE; report exact reason and responsible owner/retirement trigger |
| Successful integration | Prove frozen and final required content on intended target and authorized remote; normal child-first pointer closure |
| Abort/cancel/terminal failure | Preserve unique commits and required evidence via a verified durable ref or explicitly authorized repository evidence location; retain branch where unmerged |
| Handoff | Apply [Git-first source handoff](#git-first-source-handoff); verify exact applicable remote delivery and recipient acceptance; retain live checkout if needed or remote delivery remains pending; otherwise retire the old owned workspace after dependencies resolve |
| Crash/interrupted cleanup | Reconcile only a known exact lease; prove its owner stopped, no live process/lock or dependent checkout, no unmerged unique evidence lost and no other worktree occupant; unknown stays HOLD |
| Already retired | Revalidate exact absence, preserved evidence and branch disposition; no repeated remove or age-only prune |

## Preflight → remove → verify

1. Prove the creator or explicit exact-path cleanup authorization from the
existing owner. Recheck live owner/process/lock and child/parent consumers;
unknown is not false. Check Git status including staged/unstaged changes,
untracked and ignored evidence (ignored files can be removed by ordinary
`git worktree remove`). Review actual ignored paths; ordinary recoverable cache
may be disposed of only under existing authority, never assume every ignored
file is cache. Save unique source/evidence by its existing owner: checkpoint a
commit or named retained ref whose reachability you verify, or transfer evidence
to the authorized durable location with byte readback. Never commit credentials,
blindly copy private data or delete unresolved files. The durable reference must
survive the branch/worktree disposition.
2. Verify exact base/current HEAD/frozen commit and source/acceptance or explicit
negative outcome, child leases and pins, and current authoritative owners.
Close eligible child registered worktrees first after their checkpoint, parent
pointer and dependencies are validated. For shared or externally managed
workspaces, retain the exact owner. For a terminal nonintegrated result, preserve
its branch/ref and evidence; do not merge failing work merely to clean up.
3. Run a normal native remove from outside the worktree using the owning
repository and exact registered path. Revalidate observations immediately before
mutation. Use `git worktree remove <exact-path>` or an equivalent qualified
native owner operation, without force. If refusal, HOLD that path and resolve
the specific cause; no `git clean -fdx`, forced removal, forced branch deletion,
stale lease reset, age-based prune or killing unknown processes.
4. Prove actual absence of the exact Git registration and checkout path. Only
then consider branch retention: default preserve unmerged or externally-owned
refs; ordinary `git branch -d` is eligible only for an explicitly owned/authorized
integrated branch, current target reachability and no other checkout/consumer.
Never force-delete a branch because a task ended. A separate explicit destructive
request does not turn routine retirement into force cleanup. Record `RETIRED` only
after actual readback and checkpoint survival; retain/reconcile any remaining
registration or branch with the concrete reason, owner and next trigger.

The optional [decision helper](../scripts/worktree_lifecycle_decision.py) evaluates
a minimal projection of the owner record and current observed facts on stdin.
It is stateless, tool-neutral and read-only. It cannot observe locks, processes,
Git or evidence itself and intentionally grants **no authority**; the executor
must obtain these facts from the real owner and native controls. It returns an
eligible next step, not actual deletion or completion. Use the table directly
where the harness cannot run Python. Missing, stale or conflicting facts HOLD. The helper rejects blank/untrimmed identity fields, mixed path platforms and ambiguous dot segments; it compares lexical Windows paths case-insensitively and rejects an equivalent ordinary root. It cannot resolve filesystem links, junctions, short names, mount aliases or native ownership: those remain independently established before any removal.
Do not create a second manifest merely to invoke the helper. The projection consists of `record.identity` (task_ref, owner_ref, group_ref, repository_root, common_dir, worktree_path, branch or null, base_commit, execution_commit, child_pins map), cleanup_authorized boolean, terminal outcome and intent (retire/preserve), optional handoff_kind=source/evidence_only (omitted means source on handoff; evidence_only requires actual no source transfer), and optional branch_policy=delete_integrated. Preserve a source handoff with pending remote delivery; no local custody transfer alone makes retirement eligible. `observed.identity` is freshly verified against the record. Supply explicit booleans for owner_stopped, no_live_consumers, unlocked, clean, unique_evidence_safe, children_closed, checkpoint_reachable, registered and path_exists; additionally integration_verified on success, handoff_accepted on handoff, remote_checkpoint_verified on source handoff (actual authorized remote readback and recipient fetch, not local reachability or ACK), removal_readback after removal, and branch_unused/branch_target_reachable before ordinary branch deletion. Run `python3 <skill-root>/scripts/worktree_lifecycle_decision.py` with this JSON projection on stdin. A successful helper exit is advisory; do not treat it as mutation or proof, and do not manufacture booleans to pass. After removal, revalidate the saved preflight checkpoint and fresh actual absence; never claim live clean state for an absent checkout.

## Optional backend, not a dependency

Existing Livingware already has native-first workspace selection, exact plan
binding, two-level child integration and auxiliary retirement. Relevant upstream
lessons are narrowly adopted: Superpowers worktree
[entry](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees/SKILL.md)
and [finish](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md),
issues [2397](https://github.com/obra/superpowers/issues/2397),
[2207](https://github.com/obra/superpowers/issues/2207) and
[999](https://github.com/obra/superpowers/issues/999) expose path-only ownership,
ignored evidence and removal ordering pitfalls. Spec Kitty's pinned
[Git workflow](https://github.com/open-kitty/spec-kitty/blob/c3117586546af308dca483a86123977349418a85/docs/architecture/git-workflow.md)
and [worktrees](https://github.com/open-kitty/spec-kitty/blob/c3117586546af308dca483a86123977349418a85/docs/architecture/git-worktrees.md)
motivate one cohesive execution lane and terminal cleanup, not its registry or
new commands. Worktrunk's pinned [remove contract](https://github.com/max-sixty/worktrunk/blob/e705c7fc44513ee96e4c9e1a75ed7dbeabebd03a/docs/src/content/docs/remove.md)
is optional only after project-specific isolated Windows and Linux equivalence
tests for owner/canonical path, ignored and unmerged evidence, live or locked
worktree refusal, branch-retention outcome, synchronous removal readback and
wrong-target/no-force safety. Default background removal, auto branch deletion
or process reaping cannot replace these invariants. Worktrunk is NOT qualified
or required by this release; generic Git remains supported. No wholesale
Spec Kitty, MBSE, Spec Kit or new tool dependency.
