# Contract-first Git reconciliation for parallel requirements

Use only when independently owned work consumes or changes material versioned requirements/interfaces and will compose. The existing plan/ADR and source owner remain authoritative. No additional tracker, central contract registry, global lock, fixed approval or mandatory branch is introduced. Routine unchanged-interface work uses its existing contract and skips this reference.

## 1. Bind the work to authoritative inputs before dividing it

In the existing plan, name the integrated outcome and lead, actual provider/consumer, source repository/path and accepted requirement or function identities (where the project has them), applicable contract version, exact accepted Git commit **B**, and observable acceptance obligations. Assign independent change owners and one owner for shared source/merge mutations. An owning source is referenced, not separately copied into each team's plan. Treat a genuinely new or changed material interface as an agreement to establish first, not an instruction to wait for its implementation.

Use a normal Git branch/worktree when isolation is justified by parallel edits or the project requires it. Branch from the accepted base or explicitly record a verified inherited baseline. A work package records the requirements and interfaces it consumes, even when it changes only code or tests. Pin an external repository's authoritative contract separately; each repository has its own base, candidate and target identities. For generated copies, cite owning source and version; update them by the existing generator or synchronization method, never by independent semantic edit.

## 2. Before dependent work and at actual integration, revalidate the relevant baseline

Only recheck material consumed/changed contracts and shared mutation surfaces. Obtain **C**, the actual candidate commit; obtain **T**, the current authorized target commit by the repository's normal fetch/readback path. Do not infer current remote state from an old local HEAD. For example, in appropriate authorized Git checkout:

```bash
git fetch --no-tags <authorized-remote> <target-branch>
T=$(git rev-parse FETCH_HEAD)
C=$(git rev-parse HEAD)
B=<exact-contract-base-from-the-existing-plan>
git merge-base --is-ancestor "$B" "$C"
git merge-base --is-ancestor "$B" "$T"
git diff "$B" "$C" -- <affected-owned-contract-path>
git diff "$B" "$T" -- <affected-consumed-contract-path>
```

Do not use a stale remote name or assumed default branch as approval for integration. An intentionally rebased/squashed candidate may have a different ancestry basis: preserve original evidence and reconcile its actual new preimage; never silently choose a substitute base.

For repeated exact-path preflight, the bundled zero-dependency [contract_git_preflight.py](../scripts/contract_git_preflight.py) reads Git objects without mutation. It only needs an existing Git checkout and Python 3; use the native Git commands above if unavailable. Pass the actual authoritative paths consumed or changed in this plan, including sources on which implementation depends but which its diff does not touch:

```bash
python <skill-dir>/scripts/contract_git_preflight.py --repo <checkout> \
  --base "$B" --candidate "$C" --target "$T" \
  --path docs/requirements.md --path contracts/interface.yaml
```

Its JSON identifies three resolved commits, base ancestry, and the mode/blob identity for each exact path (or absence). It detects:

| Outcome | Disposition |
|---|---|
| UNCHANGED | No file identity change; reuse evidence only if relevant semantics/runtime and required scope remain applicable. |
| CANDIDATE_ONLY | Target has not changed this consumed source; examine authorized candidate delta as usual. |
| CONVERGED | Candidate and target have identical resulting file identity; avoid replay/overwrite. Still assess the claim and exact composition. |
| TARGET_CHANGED_CONSUMED_SOURCE | The target changed a source the candidate depends on, even when candidate did not change that file. Read target delta and rebind or revise only dependent work. |
| CONCURRENT_DELTA | Both candidate and target changed this authoritative file differently. Perform the semantic comparison below; no implicit last-writer-wins. |

Exit 0 means no detected identity conflict for specified paths; exit 1 means affected identity/history reconciliation is needed; exit 2 means invalid/unavailable input. No output proves semantic correctness, scope completeness, approval, or integration readiness. For multi-path contracts, caller names all material dependency paths; a path scanner cannot infer unstated links, a rename's semantic meaning or a contract hidden in another repository. Handle absent files or cross-repo version moves at their actual owner. Do not convert exit 1 into a global stop or force a broad scan; unrelated work can continue.

## 3. Resolve meaning using three-way evidence, not text merge status

For material target changes, compare B (prior accepted obligation), T (current accepted obligation), C (candidate proposal/implementation). Use the actual source text or versioned schema and its authority, not only a title/hash or agent summary. Follow affected need → requirement → function/contract → implementation/test and trace back. In the existing owner's record:

- Identify the affected entities/requirements, unchanged conditions, exceptions, authorization, timing/units, acceptance scenarios, and intentional additions/removals/revisions.
- Preserve target-side accepted behavior not intentionally superseded. Reconcile compatible additions; ensure child requirements still collectively cover their parent. An independently required shared control is not deleted merely because a new feature lacks its text. A rename, split or retirement has explicit old/new identity and disposition.
- Conflicting changes to the same obligation, authority or acceptance predicate require a real owner's resolution under existing authority. Do not auto-select "ours"/"theirs", restore an old full file, copy a stale contract package over the current one, or rewrite a requirement just to make a test green.
- Requalify only work and evidence whose applicable contract/implementation/configuration changed. A textual conflict resolved by Git or an identity preflight PASS does not mean there is no semantic conflict.

Use the planned integration boundary (real provider/consumer) and shared mutation owner. Confirm the integrated working result M preserves both the authorized candidate change and the current target's accepted behavior; use `git diff "$T" "$M" -- <paths>` and the same semantic mapping/affected tests as applicable. Read the actual committed M, not an earlier pre-merge sandbox. Do not manufacture a new verification phase for an already proved unchanged property.

## 4. Converge, serialize only the actual mutation, and keep evidence applicable

Immediately before the normal authorized integration/push/PR merge, re-read the actual target T; if it advanced, inspect only newly relevant changed source and recompute affected evidence. Work in its authorized isolated integration checkout; do not switch/overwrite another owner's working tree. Follow the existing repo protection, required checks and ordinary non-force fast-forward or PR merge mechanism. A rejected non-fast-forward is a legitimate race signal: fetch/reconcile, never force the canonical target. Do not require every independent branch to follow main continuously. The agreed contract allows different internal implementation schedules; qualify the minimum coherent combination and promote only when the relevant supported deployed version/authority and required final evidence are established.

After integration, prove the actual authorized remote commit/tree and required child/parent pins via ordinary readback. Preserve applicable existing tests; re-evaluate invalidated predicates and exact interface/target UAT only where required. In the existing plan, retain B/C/T/M (or native commit/PR references), affected source identities and contract decisions, evidence reused or reopened, and the next independent action. No separate change ledger or one receipt per passing test. Retire the owned worktree/temporary handoff when safe and permitted.

### Counterexample grounded in the operator test fixture

A consumer branch implements a 250 ms requirement without editing its requirement file. The target branch subsequently adopts a 200 ms requirement. Their text merge can succeed cleanly because the edits are in separate files. The preflight reports TARGET_CHANGED_CONSUMED_SOURCE; the responsible owner reassesses the affected consumer contract and test before claiming integration success. A second fixture shows different-line edits of one requirement auto-merge without Git conflict but still need semantic reconciliation. A stale normal push against a local bare remote was rejected without overwriting the accepted target. These are deterministic local Git tests, not proof of model behavior, not production authority, and not a universal semantic parser.
