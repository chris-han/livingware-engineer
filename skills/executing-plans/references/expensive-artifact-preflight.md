# Expensive artifact execution: preflight, evidence frontier, and sealed reuse

Load only before a materially expensive shared build/sign/install/integration
run or materially expensive target-specific runtime/model test, or when repeating
scans, per-file hashing or acceptance work is a demonstrated cost. This refines [Verification Ordering Economy](../../../docs/verification-impact-analysis-v1.md#marginal-assurance-across-delivery-stages)
and [execution economics](execution-economics.md); it is not another task registry,
CI service, protected policy, permission, or universal approval gate.

## Before the expensive action

1. One accountable existing owner freezes the goal, provider/consumer contracts,
   actual source/pins, expected target and topology, required acceptance and
   existing evidence. Inspect the real runner state before dispatch: an active,
   completed or ambiguous invocation returns to that owner, not another run.
   Reuse the accepted dependency frontier; do not infer ready from a green
   build command, matching file count or task status.
2. At the earliest reliable point, invoke the **actual acceptance entrypoint**
   using a tiny disposable or read-only fixture with the same path-resolution,
   manifest parser, roles, target layout and relevant runtime/authority contract.
   Exercise the actual generated/packaged path shape, relocated root, aliases,
   required tools and expected member identities. E.g., if an installed-artifact
   verifier expects a file under a particular runtime path, validate the
   configured entrypoint against the real staged layout before packaging.
   Distinguish fixture preflight from the acceptance properties introduced by
   later transformation. Do not pre-run full UAT, sign, install, or create
   consequential effects solely to test a path assertion.
   When native dependency or runtime feasibility can invalidate a costly run,
   bind the exact current dependency lock/resolved versions, target OS/architecture,
   relevant ABI, actual toolchain/runtime and effective capability (including
   loader/driver/backend when applicable). Reuse a qualified environment and its
   evidence; acquire only genuinely missing authorized inputs. Test the smallest
   real native import/loader/backend capability first, without loading model weights
   if the question is independent of them. A no-weight probe does not qualify model
   behavior. Select supported hardware-specific optimizations or a verified scoped
   fallback from the actual target capability; a limitation on one target is not
   a global downgrade decision. Retain the required functional outcome and protected
   limits. Do not make this a full machine inventory, repeated environment setup or
   production gate for ordinary portable development.
3. Compare the **exact normalized logical path → role set** owned by the
   authoritative manifest to independently observed actual members. Reject
   missing, additional, duplicate, aliased, wrong-role or same-count wrong
   member. Do not infer expected membership from the observed listing itself;
   exercise a discriminating same-count wrong-member negative on the actual
   verifier, before opening members/DBs where the boundary requires this.
   Use native canonical paths/identity checks on the target filesystem to
   reject symlinks, junctions, reparse/mount aliases and escaped roots; lexical
   checks alone cannot establish the physical topology. Reuse an already
   equivalent qualified negative; re-run it only when its relevant parser,
   topology, authority or fixture changes.
4. Compare the claim-bearing source, config, dependencies, fixture, environment,
   acceptance, runner and authority for each selected claim. An applicable
   completed receipt is reuse; a changed/missing/stale/failed/uncertain claim
   goes on the smallest current verification frontier. Keep distinct required
   pre-run predicates and later final-artifact/target checks. A later missing
   result must remain explicitly incomplete, not become a passed gate.
5. Proceed once through the usual authorized owner/operator only when required
   pre-run predicates are satisfied; recheck the actual lease, inputs, native
   gate and current effect immediately before execution. If the path contract
   fails, fix/retest that entrypoint first; do not rebuild to rediscover it.
   Keep real security, signature, protected negative, target UAT and final
   delivery checks. After a later transformation, verify properties that it
   can invalidate once at the earliest reliable boundary.

## Integrity, cache and seal boundaries

A cache hit is not proof of current content or time saved. Reuse an earlier
full cryptographic verification only if the **exact content-addressed object**
and its complete manifest, source/config/toolchain dependencies, scope,
owner, seal receipt and immutable custody are currently established by the
existing trusted artifact/cache owner. Preserve relevant signer/trust policy,
authentic provenance and any mandatory actual verification. Prefer a single
verified seal at the last mutation, and verify transfers/final install using
the existing qualified receipt/content-addressed mechanism when the recipient
can establish uninterrupted integrity. An immutable content address is not
itself an immutable storage guarantee: writable path, alias, reparse,
changed owner, incomplete manifest, unknown provenance, or mutable/untrusted
recipient state demands actual revalidation at the appropriate boundary.

Do not reconstruct a seal from a path, file size, file count, mtime or an
unverified cached hash; never substitute a metadata shortcut for a required
actual digest/signature. Changed inputs invalidate only their affected
claim/closure. Do not skip a protected rule, hash verification or negative
control just to speed up a run. If membership/integrity cannot safely be
proved without a scan, perform the necessary scan; if the scan is repeated,
measure and explain exactly which distinct trust boundaries require it.
Use existing native artifact store/runner capabilities; do not invent a cache,
database, broad exclusion policy or second owner.

## Measure before optimizing

Use existing runner evidence (or a bounded probe if a material cost is
unknown). Separate scan, per-file stat/hash/read, copy, build, cache verification,
sign/install, test and recovery. Record same-clock monotonic intervals, process
CPU time if measured, read/write byte volume, files read, hash invocations and
copy operations, exact artifact and cache-hit/miss provenance. Counters may
overlap across tools/nested processes: keep their scopes and units. Do not add
inclusive timings, I/O counters or overlapping runs as elapsed wall time.
Measure the interval union on one clock; multiplicity excess (sum of stage durations minus union) counts triple overlap twice, not elapsed time with concurrency. Unallocated gap is not automatically
wait, model time, or disk bottleneck. Unknown is not zero. Keep raw existing
measurements at their owner, not a new log system.

Only compare equivalent input, output and acceptance with changed variable
identified. For a slow small-file seal, distinguish initial full verification,
cache readback, repeat verification, copy/installation and later mutable
boundary checks; actual bytes/read counts alone do not establish discretionary
waste. Prefer an owner-approved immutable cache/seal optimization or reduced
duplicate readback **after** proving the same assurance. A cache-hit timer
does not prove dependency reinstall, and a lower command wall time without the
same verified result is not an efficiency win.

## Bounded failure experiment

Freeze one hypothesis, cheapest distinguishing observable, source/candidate,
single variable, required negative controls, and stop condition before another
expensive experiment. Reuse existing events/traces and exact prior failure
evidence; inspect actual effect state before any retry. On failed hypothesis,
stop changing its variants, revise the causal model and choose a different
cheap probe (or report INCONCLUSIVE). Stop on sufficient evidence, a predeclared
resource/time ceiling, actual authority failure, or no new information. Do not
repeat an identical failed test in an unchanged environment, inflate batches
around an unexplained event chain, transfer the same expensive run to another
owner, or infer closure from a mock. Apply [systematic debugging](../../systematic-debugging/SKILL.md)
and the existing Local CI/evidence-reuse plan, where applicable.

## Optional executable projection checker

Use the existing runner first. When no equivalent machine-readable validation
exists for a material manifest/path gate, the stateless stdlib helper
`python3 <skill-root>/scripts/expensive_run_preflight.py` reads JSON on stdin.
It does not open manifests, hash artifact bytes, execute a probe, verify privileges,
lock, dispatch or skip any protected gate. It checks only the projection supplied
from the trusted owner and actual validated observations. Do not manufacture
booleans, declare untrusted input authoritative, or create a parallel tracker.
Run the actual entrypoint and obtain evidence from the existing owners first.

- `run`: run_id, task_ref, owner_ref, candidate_ref, entry_ref, platform
  (windows/posix), exact expected_members array of {path,role},
  expected_members_digest (SHA-256 of UTF-8 canonical JSON logical path→role map,
  sorted keys, no extra whitespace, ensure_ascii false; not artifact content),
  explicit required_claim_ids list (empty only for an owner-frozen zero),
  exclusive_owner_verified, effect_state (only not_started eligible), basis object.
- `preflight`: exact matching run_id/task_ref/owner_ref/candidate_ref/entry_ref/platform,
  basis, authoritative expected_members_digest and required_claim_ids, receipt_ref,
  PASS result, actual_entry_executed, receipt_verified, no_consequential_effect_verified,
  same_count_wrong_member_rejected, membership_negative_receipt_ref,
  independently observed_members array. Paths are logical relative forward
  slash manifest identities; exact spelling and role must match; Windows case
  aliases and dot segments are rejected. Native root/custody checks are still
  required at the actual boundary.
- `basis` (run and each claim): exact relevant source, config, dependencies,
  fixture, environment, acceptance, runner and authority references. These
  are actual immutable or qualified inputs, not arbitrary labels; project
  owners decide claim scope and retain independent reviewer requirements.
- `claims`: list {claim_id,kind:"check"|"artifact",basis,required_before_run,
  prior:{claim_id,kind,basis,result,receipt_ref,receipt_verified,...}}.
  Required claim identities must exactly match the frozen required_claim_ids set
  on run and verified preflight; omission or downgrading a required flag HOLDs.
  Artifact claims also require current artifact and prior artifact identity:
  sha256, custody_ref and boundary (typed mutable/untrusted/immutable_verified). Immutable reuse additionally requires
  current immutable_custody_verified and prior seal_verified/seal_ref. Mutable,
  untrusted or custody-lost content requires current_integrity_verified and a
  trusted receipt's verified_run_id equal to this run, same typed boundary, and
  prior.current_verification: verified true plus exact run_id/task_ref/owner_ref/
  candidate_ref/entry_ref/platform, claim_id, basis, sha256, custody_ref,
  boundary, and receipt_ref matching the actual trusted prior receipt.
  A current boolean or run ID alone is not sufficient. Do not use the helper's
  output as evidence of actual digest verification or signature. A later
  CHECK_CURRENT is not a passed claim.
- Optional `metrics` rows: stage (scan/hash/copy/install/cache_verify/build/
  preflight/test/other), clock_ref, start_ns/end_ns, optional cpu_ns,
  bytes_read/bytes_written/files_read/hash_calls/copies. Report unknown for
  missing/mixed clock or invalid metrics, not fabricated totals. The interval
  union summary is only for supplied same-clock rows, not full task wall time.
  overlap_ns is multiplicity excess (sum of intervals minus union), not the
  elapsed interval with at least two concurrent stages.

Exit 0 READY_FOR_OWNER_RECHECK is advisory only; exit 2 HOLD means a pre-run
condition needs real reconciliation. A known prior completed effect is not
authorization to repeat. This helper is not a substitute for necessary
independent verification, final-byte integrity, target acceptance or signing
gates, and no additional approval is implied.

## Upstream precedent (scope, not claimed cache implementation)

Spec Kit's pinned [contract-driven development](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/docs/how-to/contract-driven-development.md),
[implement pre-phase quality gate](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/implement.md),
[tasks template](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/tasks-template.md),
[bug assessment](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-assess.md),
[bug fix](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-fix.md),
[bug test](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-test.md)
and [test matrix](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/test.yml)
support pinned provider/consumer contracts, independent story tests, pre-phase
validation, falsifiable hypotheses, narrow relevant tests and exact fix checkout.
Do not claim they implement optimized per-file content-addressed seal reuse.
Livingware's existing VIA, single owner, contract-first, and debugging rules
remain canonical; the new delta is the executable path/member preflight and
explicit evidence/custody/cost boundary for expensive artifact work.
