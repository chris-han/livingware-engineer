## Codex Goals

When a Codex `/goal` is active, keep it as the host-level persistent objective. Livingware plans refine that objective with an executable stopping criterion, verification surface, recovery policy, and permitted terminal dispositions; they must not create a second competing goal authority.

Map the lifecycle as: Goal outcome/constraints -> Livingware plan execution -> check evidence -> continue after non-terminal observations -> complete only on the plan/Goal finish line -> report blocked only when no authorized path remains or user intervention is required. An intermediate GREEN, completed task, review, or browser pass must not complete the Goal unless it is the Goal's declared finish line. Progress messages remain non-blocking. Respect Codex's own Goal pause/resume/clear controls and host-enforced budget stops.

## Optional graph indexing

Direct Git and source inspection are the default. Consider an already authorized index only if a material cross-module or multi-hop dependency question survives direct inspection and the exact repository root, revision and coverage can be verified. Do not index automatically on worktree creation or entry, enable new tools, or reuse a main index as evidence for a divergent worktree. Recheck graph findings against source; if coverage is stale or index cost is not justified, return to direct inspection. Retire only owned temporary index state through its normal owner.

## Environment Detection

Skills that create worktrees or finish branches should detect their
environment with read-only git commands before proceeding:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

- `GIT_DIR != GIT_COMMON` → check the submodule and linked-worktree indicators before creating another checkout.
- `BRANCH` empty → detached HEAD. Check the host's actual Git capabilities and the selected scope before any mutation.

See `using-git-worktrees` Step 0 and `finishing-a-development-branch`
Step 1 for how each skill uses these signals.

## Codex App Finishing

When a required operation is blocked, verify the actual Git state, ownership, permissions and host capability. Preserve existing staged and unstaged work. Use the app's available branch or handoff controls only for an authorized integration action. An unavailable operation does not authorize a commit, remote side effect or extra handoff. Continue independent local checks and report any remaining required decision.
