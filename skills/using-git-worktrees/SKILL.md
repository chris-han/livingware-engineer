---
name: using-git-worktrees
description: Choose or manage Git worktree isolation when concurrent changes, rollback, or host separation makes isolation necessary.
---

# Using Git Worktrees

## Overview

Choose workspace isolation in proportion to the change's impact radius. Keep small, reversible work in a clean checkout; use a worktree when isolation materially reduces coordination or rollback risk. Prefer your platform's native worktree tools when isolation is needed, and fall back to manual git worktrees only when no native tool is available.

**Core principle:** Detect existing isolation and repository state first. Then choose in-place or isolated work from observable impact signals. Never add branch ceremony that does not reduce meaningful risk.

Read-only inspection ordinarily needs no worktree. Isolate only where real concurrent mutation, integration risk or rollback requires it; preserve existing independently authorized work.

## Worktree lifecycle contract

A worktree is not merely a temporary directory. For governed or plan-driven work it is an execution resource with an explicit owner, integration target, and retirement condition.

When an authoritative current plan/spec exists, bind the worktree lifecycle in that owner as soon as the workspace is selected. Use repository-native metadata fields when available; otherwise record the smallest equivalent fields in the current editable plan:

```yaml
execution_mode: isolated_worktree
execution_worktree: <absolute worktree path>
execution_branch: <branch name>
execution_base_branch: <intended merge target>
worktree_base_commit: <commit the branch/worktree forked from>
worktree_created_by: <this workflow | external | unknown>
worktree_cleanup_authorized: <true | false | unknown>
execution_commit: <latest frozen execution/evidence snapshot, when one exists>
worktree_state: ACTIVE
```

`execution_commit` is a **snapshot binding**, not a moving alias for HEAD. Update it only when a plan intentionally freezes a new execution/evidence snapshot. A later metadata-only plan commit does not silently rewrite the snapshot it documents.

The authoritative plan is the lifecycle ledger. Do not create a second worktree-tracking document merely to remember path/branch state.

For task ownership, grouped child/submodule leases, terminal outcomes and crash reconciliation, apply [Worktree lifecycle](references/worktree-lifecycle.md). Its optional stateless decision helper never grants cleanup authority. For source handoff, apply [Git-first source handoff](references/worktree-lifecycle.md#git-first-source-handoff): commit and push the scoped checkpoint, verify authorized remote delivery and recipient acceptance before retirement; preserve pending remote delivery without blocking independent work. Do not infer ownership from placement, age or a clean checkout.

### Entry invariants

Before substantive work in a linked worktree:

- verify the actual `git rev-parse --show-toplevel`, branch, and common-dir state;
- verify the worktree path and branch match the authoritative plan when the plan already declares them;
- resolve and record the intended integration/base branch before execution, unless the repository workflow explicitly defers that choice; for new development worktrees use the synchronized canonical development branch (normally `main`), not the incidental current HEAD; inspect divergence of reused worktrees and reconcile material changes safely before continuing;
- record whether this workflow created the exact worktree and therefore owns cleanup;
- if a pre-existing worktree is reused, do not claim creation or cleanup ownership unless explicitly granted;
- commit the lifecycle binding early enough that later recovery does not depend on chat history.

If observed workspace state conflicts with the plan, fail closed and repair the plan/workspace binding before continuing. Do not execute from one worktree while the authoritative plan points at another.

### Exit invariant

Creating the worktree does not complete its lifecycle. A linked worktree remains `ACTIVE` until the branch-completion workflow proves one of these states:

- `MERGED`: the frozen/verified work is reachable from the intended integration target;
- `PR_OPEN`: the branch is pushed and the worktree is intentionally retained for review;
- `PRESERVED`: an explicit user instruction or repository policy requires keeping the branch/worktree;
- `RETIRED`: merge/discard closure is complete and authorized cleanup has removed the worktree.

Use `finishing-a-development-branch` to perform merge, parent/submodule pointer updates when needed, merged-state verification, authorized remote synchronization/readback, branch deletion, and worktree retirement. Never treat a final commit or a green test run as implicit worktree closure.

Apply [Plan integration and retirement](../finishing-a-development-branch/references/plan-integration-and-retirement.md). `MERGED` alone is not plan completion: cleanup must reach `RETIRED` for workflow-owned execution worktrees unless a user/repository exception is bound. Do not set preservation or cleanup-denial metadata merely to manufacture an earlier stopping point. For a temporary validation or staging workspace, use the [auxiliary retirement path](../finishing-a-development-branch/references/plan-integration-and-retirement.md#auxiliary-workspace-retirement) at that activity's exit, not at the parent plan's exit.


## Shared WSL source and Windows build environments

For shared-source Windows builds, read [generic source/build isolation](references/windows-source-and-build.md). The consuming project owns concrete source/cache paths, supported shells, toolchains and build/release procedures in its project skill and existing operator. Keep the maintained source separate from disposable execution state; preserve reusable caches and verify owned-stage cleanup.

## Step 0: Detect Existing Isolation

**Before creating anything, check if you are already in an isolated workspace.**

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

**Submodule guard:** `GIT_DIR != GIT_COMMON` is also true inside git submodules. Before concluding "already in a worktree," verify you are not in a submodule:

```bash
# If this returns a path, you're in a submodule, not a worktree — treat as normal repo
git rev-parse --show-superproject-working-tree 2>/dev/null
```

**If `GIT_DIR != GIT_COMMON` (and not a submodule):** You are already in a linked worktree. Skip to Step 2 (Project Setup). Do NOT create another worktree.

Report with branch state:
- On a branch: "Already in isolated workspace at `<path>` on branch `<name>`."
- Detached HEAD: "Already in isolated workspace at `<path>` (detached HEAD)." Verify ownership separately; create a branch only if the authorized integration action requires one.

**If `GIT_DIR == GIT_COMMON` (or in a submodule):** You are in a normal repo checkout. Check cleanliness before choosing a strategy:

```bash
git status --short
```

### Impact-radius decision

Work in place without asking about a branch or worktree only when every condition below is true:

- the checkout is clean;
- the task is confined to one repository and an existing component or flow;
- it changes no public API/contract, persistence schema or migration, dependency, deployment/runtime configuration, generated artifact, or cross-repository pin;
- the change and its focused test are straightforward to review and revert;
- the user has not requested isolation.

Use isolation when any of these signals is present: multiple repositories or independently coordinated tasks, governed implementation-plan execution, public contracts, persistence/migrations, dependencies, deployment/runtime configuration, generated artifacts, risky refactoring, a dirty checkout that may overlap, or uncertainty about the impact radius.

If isolation is indicated, create or enter a safe isolated workspace automatically when repository and harness policy permit it. Worktree creation is a reversible local safety action, not a default approval gate. Honor any explicit user preference against isolation or for a specific workspace strategy; involve the user only when no safe authorized isolation path exists.

## Step 1: Create Isolated Workspace

**Choose the authorized location before selecting a creation mechanism.** Apply Directory Selection below to both native tools and manual Git. A repository-specific or explicit owner placement rule overrides harness defaults.

### 1a. Native Worktree Tools (preferred)

Isolation has been selected by the impact-radius decision. Do you already have a way to create a worktree? It might be a tool with a name like `EnterWorktree`, `WorktreeCreate`, a `/worktree` command, or a `--worktree` flag. If you do, use it only when it can create the worktree in the authorized directory; verify the actual canonical root before Step 2.

Native tools can manage branch creation and cleanup, but cannot override repository placement rules. If a native tool cannot honor the required directory, use the authorized manual Git fallback when supported by repository/harness policy. Otherwise report the blocker; do not create an external worktree or silently change isolation strategy.

### 1b. Git Worktree Fallback

**Use this when no suitable native tool can honor the authorized location.** Create a worktree manually using the Git executable native to the target filesystem; retain its lifecycle binding.

#### Directory Selection

Follow this priority order for every creation mechanism. Explicit owner and repository placement requirements always beat observed filesystem state and native tool defaults.

1. **Check your instructions for a declared worktree directory preference.** If the user has already specified one, use it without asking.

2. **Check for an existing project-local worktree directory:**
   ```bash
   ls -d .worktrees 2>/dev/null     # Preferred (hidden)
   ls -d worktrees 2>/dev/null      # Alternative
   ```
   If found, use it. If both exist, `.worktrees` wins.

3. **If there is no other guidance available**, default to `.worktrees/` at the project root.

Use persistent repository-local storage by default. Do not place execution worktrees, temporary source clones, or copied dependency stores in RAM-backed filesystems (such as `/dev/shm` or tmpfs), OS temporary directories, another drive, or an external harness location merely to improve speed or work around capacity. Any exception to an explicit repository placement rule requires owner authorization. Small disposable test fixtures and separately authorized native build environments retain their own rules. If the required location is unavailable or lacks capacity, report the concrete blocker instead of silently substituting storage. For an existing out-of-policy checkout, coordinate with its execution owner, preserve dirty work and lifecycle bindings, and relocate or retire it only after verifying safe ownership and integration. Do not interrupt active executors or delete shared caches.

#### Safety Verification (project-local directories only)

**MUST verify the exact selected directory is ignored before creating worktree:**

```bash
# LOCATION is the one directory selected above
git check-ignore -q "$LOCATION" 2>/dev/null
```

**If not ignored:** use an already ignored, authorized path when available. An appropriate local Git exclude can protect a permitted checkout without a tracked change. Edit `.gitignore` only when the task authorizes that change, and commit it only when the task authorizes a commit. Preserve the ignore check and required isolation.

**Why critical:** Prevents accidentally committing worktree contents to repository.

#### Create the Worktree

```bash
# Determine path based on chosen location
path="$LOCATION/$BRANCH_NAME"

# BASE_COMMIT is the verified synchronized canonical development commit,
# or an explicitly authorized alternative base.
git worktree add "$path" -b "$BRANCH_NAME" "$BASE_COMMIT"
cd "$path"
```

**Permission failure:** If worktree creation is blocked, report the exact failure
and preserve the required isolation boundary. Ask the user to fix permissions,
authorize another isolated location/tool, or explicitly authorize in-place work
when repository policy permits it. Do not silently continue in the current
checkout when isolation was required.

## Step 2: Project Setup

Use direct Git/search first. If a material structural dependency question survives direct inspection, consult [optional graph indexing](../using-superpowers/references/codex-tools.md#optional-graph-indexing); confirm coverage for the exact worktree, not only main.

Inspect the repository's declared package manager, lockfile, and existing
environment. Install only prerequisites that are actually missing, using the
project's own pinned setup path. Do not run every matching command or infer Poetry
from `pyproject.toml` alone.

```bash
# Examples only after the matching manager/lockfile is confirmed and setup is needed
pnpm install --frozen-lockfile  # pnpm-lock.yaml / declared pnpm
npm ci                          # package-lock.json / declared npm
uv sync                         # uv.lock / declared uv
poetry install                  # poetry.lock / declared Poetry
cargo build --locked            # Cargo.lock
go mod download                 # go.mod
```

## Step 3: Establish the affected baseline before mutation

Pin the actual base and reuse relevant valid evidence before edits. Run the smallest affected baseline only if needed to distinguish pre-existing failures from the planned change. Route unexplained relevant baseline failures to debugging; unrelated baseline failures do not block isolated work. Baseline evidence does not replace the final verification of the changed candidate.

## Quick Reference

| Situation | Action |
|-----------|--------|
| Already in linked worktree | Skip creation (Step 0) |
| In a submodule | Treat as normal repo (Step 0 guard) |
| Clean, single-repo, reversible, boundary-preserving change | Work in place without asking |
| Cross-repo, plan-driven, boundary-changing, dirty, or uncertain change | Use isolation automatically unless explicitly prohibited or user intervention is required |
| Native worktree tool honors authorized placement | Use it (Step 1a) |
| No suitable native tool honors authorized placement | Authorized Git worktree fallback (Step 1b), otherwise report blocker |
| `.worktrees/` exists | Use it (verify ignored) |
| `worktrees/` exists | Use it (verify ignored) |
| Both exist | Use `.worktrees/` |
| Neither exists | Check instruction file, then default `.worktrees/` |
| Directory not ignored | Select a safe authorized path or establish an authorized ignore rule |
| Permission error on create | Preserve required isolation; resolve permissions or get explicit authorization for an allowed alternative |
| Relevant baseline checks fail | Report concisely and investigate; ask only if user intervention is required |
| Proven unrelated baseline failure | Record provenance; do not blanket-block isolated work |
| Prerequisites already present | Skip installation |

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "I'm obviously not in a worktree — no need to check" | Run Step 0. Harness-created isolation and submodules both fool eyeballing; the detection commands settle it. |
| "Every code change is safer in a worktree" | Isolation has coordination and cleanup cost. For a clean, bounded, reversible change with no boundary impact, work in place. |
| "It only touches one file, so it is low impact" | File count is not impact radius. Contracts, schemas, dependencies, runtime configuration, generated artifacts, and cross-repository pins require isolation even with a tiny diff. |
| "`git worktree add` is quicker than hunting for a native tool" | Prefer a suitable native tool that honors owner placement and lifecycle; otherwise use authorized Git fallback. Native automation does not override repository policy. |
| "The worktree directory is surely ignored already" | Run `git check-ignore`. An unignored worktree directory commits the whole tree into the repo. |
| "Any directory name works" | Explicit instructions beat an existing project-local directory, which beats the `.worktrees/` default. |
| "The workspace is fresh — baseline evidence can wait" | Before edits, reuse valid baseline evidence or run only the affected scope. |
