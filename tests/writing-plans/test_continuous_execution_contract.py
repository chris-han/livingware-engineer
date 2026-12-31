from pathlib import Path
R=Path(__file__).resolve().parents[2]
def t(p): return (R/p).read_text()

def phase(name):
 root = t(f"skills/{name}/SKILL.md")
 detail = {
  "writing-plans": "skills/writing-plans/references/detailed-plan-workflow.md",
  "executing-plans": "skills/executing-plans/references/detailed-execution-workflow.md",
 }.get(name)
 return root + "\n" + (t(detail) if detail else "")

def test_contract():
 assert "Execution Continuity Contract" in phase("writing-plans")
 assert "intermediate GREEN MUST NOT be interpreted as plan completion" in phase("writing-plans")
 assert "A GREEN checkpoint advances plan state; it does not return control to the user." in phase("executing-plans")
 assert "Repository plan-state gate" in phase("executing-plans")
 assert "plan-state validator/linter" in phase("executing-plans")
 assert "Keep task/phase state separate from plan-level state." in phase("executing-plans")
 assert "User Intervention Necessity Test" in t("docs/mvl-laws.md")
 assert "Progress reporting is observational, not a synchronization barrier." in t("docs/mvl-laws.md")
 assert "ask for consent before creating one" not in t("skills/using-git-worktrees/SKILL.md")
 assert "When a Codex `/goal` is active" in t("skills/using-superpowers/references/codex-tools.md")

def test_plan_integration_authority_contract():
 policy=t("skills/finishing-a-development-branch/references/plan-integration-and-retirement.md")
 assert "## Plan integration and retirement" in t("docs/mvl-laws.md")
 for invariant in (
  "canonical main branch",
  "Integrate, synchronize, and retire",
  "automated UAT",
  "remote reachability",
  "child repositories",
  "Immediately before packaging",
  "recursive delivery dependency pins",
  "included qualification evidence and material exclusions",
  "reconciliation and re-freezing before packaging",
  "do not rebuild solely for documentation-only advances",
  "report remote delivery as pending",
  "Agent-authored plan text is not an independent authorization source",
  "deployment, production publication",
  "unqualified production changes",
  "exception's actual user instruction or repository policy",
 ):
  assert invariant in policy, invariant
 for skill in ("writing-plans", "executing-plans", "finishing-a-development-branch", "verification-before-completion", "using-git-worktrees"):
  assert "references/plan-integration-and-retirement.md" in phase(skill),skill


def test_plan_completion_requires_retirement_evidence():
 finish=t("skills/finishing-a-development-branch/SKILL.md")
 assert "For plan execution, use the default integration-and-retirement path" in finish
 for invariant in (
  "For non-plan work, use the same authority test",
  "If the user/repository has settled the action and target, proceed within scope",
  "otherwise ask only the unresolved integration decision",
  "or impose a fixed menu",
  "Explicit destructive discard retains its separate confirmation",
  "Type 'discard' to confirm.",
 ):
  assert invariant in finish, invariant
 assert "Present the menu exactly as written" not in finish
 assert "Never `--force` on your own initiative" in finish
 verify=t("skills/verification-before-completion/SKILL.md")
 assert "merged-result verification" in verify
 assert "authorized remote reachability" in verify
 assert "Integrate, synchronize, and retire" in phase("writing-plans")
 assert "remote synchronization/readback" in phase("executing-plans")
 assert finish.index("#### Synchronize and verify the authorized remote") < finish.index("## Step 6: Cleanup Workspace")
 assert "do not force-push" in " ".join(finish.split())
 assert "canonical integration" in t("docs/mvl-laws.md")
 assert "worktree removal and execution-branch retirement" in verify
 worktree=t("skills/using-git-worktrees/SKILL.md")
 assert "`MERGED` alone is not plan completion" in worktree


def test_single_executor_source_contract():
 law = t("docs/mvl-laws.md")
 assert "One accountable agent" in law
 assert "Do not spawn or delegate to autonomous subagents" in law
 assert "existing executors independently authorized by the user" in law
 assert "concurrent deterministic tools and asynchronous jobs" in law
 assert "actual authorized owner" in law
 assert "never spawn, delegate to, or orchestrate agents" in phase("executing-plans")
 for retired in ("dispatching-parallel-agents", "subagent-driven-development"):
  assert not (R / "skills" / retired).exists(), retired


def test_resumable_execution_economy_contract():
 planning = t("skills/writing-plans/SKILL.md")
 executing = t("skills/executing-plans/SKILL.md")
 verify = t("skills/verification-before-completion/SKILL.md")
 economy = t("skills/executing-plans/references/execution-economics.md")
 for invariant in ("current execution frontier", "Do not duplicate skill procedures"):
  assert invariant in planning, invariant
 for invariant in (
  "read that frontier and relevant changes first",
  "Single mutation owner",
  "stop only the affected mutations",
  "in-flight atomic operation reach safe closure",
  "Do not reissue an operation",
  "consume its bounded result",
  "restart completed stages",
 ):
  assert invariant in executing, invariant
 assert "without requiring a client rebuild" in verify
 assert "no additional per-test ledger" in economy
 assert "Do not introduce a mandatory receipt" in economy


def test_evidence_earning_retry_and_decision_boundary_recovery():
 executing = t("skills/executing-plans/SKILL.md")
 recovery = executing.split("**Decision-boundary recovery:**", 1)
 assert len(recovery) == 2, "recurring blockers must trigger parent decision reassessment"
 rule = recovery[1].split("\n\n", 1)[0]
 for invariant in (
  "source, applicable scope and change authority",
  "binding user, system, legal, safety and authorization constraints",
  "observed capability and resource conditions",
  "engineering estimates, selected methods and assumptions",
  "Calibrate empirical thresholds with scoped evidence",
  "without weakening protected limits or acceptance",
  "owning parent plan or earlier decision",
  "reopen alternative paths",
  "unjustified self-imposed limits",
  "unchanged higher-level boundaries",
  "affected dependency edges and evidence",
  "No new tracker, approval or retry-count gate",
 ):
  assert invariant in rule, invariant
 debugging = t("skills/systematic-debugging/SKILL.md")
 assert "actual effect and authorization contract" in debugging
 assert "new distinguishing evidence or eliminate a credible hypothesis" in debugging
 assert "do not repeat the unchanged probe" in debugging
 assert "executing-plans/SKILL.md#goal-preserving-recovery--stop-has-the-burden-of-proof" in debugging
 assert "Uncertain effects" in debugging



def test_dependency_applicability_guidance():
    """Static instruction-source contract; not an observed agent behavior."""
    ref = t("skills/writing-plans/references/computational-dependencies.md")
    for skill in ("writing-plans", "executing-plans"):
        text = t(f"skills/{skill}/SKILL.md")
        assert "#applicability-and-entry" in text, skill
        assert "materially coupled" in text.lower(), skill
    for invariant in (
        "prose or table", "derive the minimum package graph", "not readiness",
        "existing authoritative plan", "indispensable", "not infer authority",
        "same unchanged snapshot", "actual stage timings",
    ):
        assert invariant in ref, invariant


def test_dependency_projection_boundaries():
    """Execute the existing operator against synthetic package/evidence cases."""
    import copy
    import json
    import subprocess
    import sys
    import tempfile

    script = R / "skills/writing-plans/scripts/dependency_operator.py"
    with tempfile.TemporaryDirectory() as tmp:
        plan = Path(tmp) / "plan.md"
        plan.write_text("# Simple plan\n1. Inspect.\n2. Repair.\n")
        def run(*args):
            return json.loads(subprocess.check_output([sys.executable, str(script), *map(str, args)]))
        assert run("ready", plan)["status"] == "NOT_APPLICABLE"
        plan.write_text("# Coupled plan\n| GPU | UI | publisher | final acceptance |\n")
        # Computation does not infer the graph; the workflow owns applicability.
        assert run("validate", plan)["status"] == "NOT_APPLICABLE"

        def package(prop, **kw):
            return dict(source="fixture requirement", check="fixture check",
                        authorized=True, produces=[prop], **kw)
        draft = dict(revision="r1", goal=[["ui"], ["gpu"], ["release"], ["target-proof"]],
                     packages={"ui": package("ui"), "gpu": package("gpu", resources=["GPU"]),
                               "release": package("release", requires=[["ui"], ["gpu"], ["publisher"]],
                                                  acceptance=[["target-proof"]])},
                     facts={}, occupied=["GPU"])
        for item in draft["packages"].values():
            item["authorized"] = False
        def declare(snapshot):
            plan.write_text("```livingware-dependencies\n" + json.dumps(snapshot) + "\n```\n")
        declare(draft)
        assert run("ready", plan)["ready"] == []
        active = copy.deepcopy(draft)
        for item in active["packages"].values():
            item["authorized"] = True
        declare(active)
        result = run("ready", plan)
        assert result["ready"] == ["ui"] and result["missing_goal"]
        before = Path(tmp) / "before.json"
        before.write_text(json.dumps(active))
        unchanged = run("impact", plan, "--before", before)
        assert unchanged["potentially_affected"] == [] and unchanged["newly_ready"] == []
        false_edge = copy.deepcopy(active)
        false_edge["packages"]["ui"]["requires"] = [["publisher"]]
        declare(false_edge)
        assert run("ready", plan)["ready"] == []
        # Correct only the unnecessary edge, retaining the real final gate.
        declare(active)
        assert run("ready", plan)["ready"] == ["ui"]
        active["packages"]["ui"]["state"] = "done"
        active["facts"]["ui"] = [dict(property="ui", ref="ui-observed", status="SATISFIED")]
        before.write_text(json.dumps(active))
        active["revision"] = "r2"
        active["occupied"] = []
        declare(active)
        impact = run("impact", plan, "--before", before)
        assert impact["newly_ready"] == ["gpu"] and impact["preserved_acceptance"] == ["ui"]
        assert run("ready", plan)["missing_goal"]
        before.write_text(json.dumps(active))
        active["facts"]["gpu"] = [dict(property="gpu", ref="gpu-observed", status="SATISFIED")]
        active["facts"]["publisher"] = [dict(property="publisher", ref="publisher-observed", status="SATISFIED")]
        active["packages"]["gpu"]["state"] = "done"
        active["revision"] = "r3"
        declare(active)
        impact = run("impact", plan, "--before", before)
        assert impact["newly_ready"] == ["release"] and "ui" in impact["preserved_acceptance"]
        active["packages"]["release"]["state"] = "done"
        active["facts"]["release"] = [dict(property="release", ref="assembled", status="SATISFIED")]
        declare(active)
        assert "release" not in run("ready", plan)["accepted"]
        assert run("ready", plan)["missing_goal"]


def test_attention_isolation_guidance():
    """Instruction-source contract only, not live runtime or agent evidence."""
    planning = t("skills/writing-plans/SKILL.md")
    execution = t("skills/executing-plans/SKILL.md")
    assert "#attention-isolation" in planning
    assert "#optional-estimated-critical-path" in planning
    timing = t("skills/writing-plans/references/computational-dependencies.md")
    for term in ("authorized Runtime Operations/Decision Engine arbitration interface",
                 "verify its actual capability", "decision/receipt", "standalone CLI",
                 "not verified Runtime integration", "implicit network call"):
        assert term in timing, term
    rule = execution.split("### Attention isolation", 1)[1].split("\n**", 1)[0]
    for phrase in ("Direct communication", "publication (durable availability)",
                   "delivery/read, wake and preemption", "natural safe checkpoint",
                   "coalesce duplicate/nonurgent", "reason, next trigger and expiry/reassessment",
                   "prevent starvation", "URGENT label is not wake or preemption authority",
                   "authorized host/runtime", "atomic operation", "needless model calls",
                   "continue independent authorized work", "No new coordination owner"):
        assert phrase in rule, phrase


def test_native_dependency_cli_guidance():
    """Native command routing source contract, not a live Runtime integration test."""
    planning = t("skills/writing-plans/SKILL.md")
    execution = t("skills/executing-plans/SKILL.md")
    reference = t("skills/writing-plans/references/computational-dependencies.md")
    for skill in (planning, execution):
        assert "#native-core-cli" in skill
        assert "invoke" in skill
        assert "bundled Livingware" in skill
    for text in ("semantier-cli core knowledge capabilities",
                 "semantier-cli core operations validate <governed-plan>",
                 "semantier-cli core operations ready <governed-plan>",
                 "semantier-cli core operations next <governed-plan>",
                 "semantier-cli core operations impact <governed-plan> --before <prior-plan>",
                 "semantier-cli core operations explain <governed-plan> --package <id>",
                 "semantier-cli core operations resume <governed-plan>",
                 "operations.critical-path", "same authoritative input",
                 "already returns the ready frontier", "not to bypass",
                 "once", "do not repeat the same projection",
                 "ordinary Codex engineering", "bundled Livingware operator",
                 "no Semantier installation or capability discovery",
                 "independent fixed source copy", "without duplicating algorithms",
                 "not a mandatory dependency", "Semantier can use Livingware for engineering"):
        assert text in reference, text


def test_development_release_boundary_guidance():
    """Static guidance controls; not evidence of executed or signed acceptance."""
    law = t("docs/mvl-laws.md")
    rule = law.split("#### Development and production release are different gates", 1)
    assert len(rule) == 2
    rule = rule[1].split("\n**Contract first", 1)[0]
    for phrase in ("DEVELOPMENT / TEST", "PRODUCTION RELEASE",
                   "production-only", "missing production publisher",
                   "real functional and UAT", "actual authorized DEV",
                   "must not block", "production marketplace",
                   "cannot claim production readiness", "applicable evidence",
                   "actual authentication", "data isolation", "enforced protection",
                   "never fabricate or bypass"):
        assert phrase in rule, phrase
    for skill in ("executing-plans", "test-driven-development", "verification-before-completion"):
        entry = t(f"skills/{skill}/SKILL.md")
        assert "#development-and-production-release-are-different-gates" in entry, skill
        # Installed skills must carry the operative distinction even without source docs.
        assert "DEV" in entry and "publisher" in entry and "signing" in entry, skill


def test_functional_acceptance_before_packaging_guidance():
    """Static guidance must separate functional completion from installed-form claims."""
    law = t("docs/mvl-laws.md").split("**Functional acceptance before packaging:**", 1)[1].split("**PRODUCTION RELEASE:**", 1)[0]
    for phrase in ("shortest real supported authorized executable entrypoint",
                   "does not imply a package build, local installation or signing predicate",
                   "explicitly selected acceptance claim or actual changed behavior requires that form",
                   "package identity", "protected native interfaces", "keep that qualification separate",
                   "deferred or unverified", "Never claim installed/package readiness",
                   "silently change binding acceptance", "bypass a platform protection"):
        assert phrase in law, phrase
    assert "do not add a package build or local installation goal by default" in t("skills/writing-plans/SKILL.md")
    execution = t("skills/executing-plans/SKILL.md")
    assert "do not wait for packaging or local installation unless" in execution
    assert "leaving separate unverified package claims open" in execution
    completion = t("skills/verification-before-completion/SKILL.md")
    assert "may close without packaging or local installation" in completion
    assert "never report installed-form acceptance from that DEV evidence" in completion

def test_cross_boundary_escalation_guidance():
    """Static decision-table and conflict controls, not live agent behavior."""
    execution = t("skills/executing-plans/SKILL.md")
    rule = execution.split("## External dependency handoff and event-driven resumption", 1)[1]
    table = rule.split("### Attention isolation", 1)[0]
    cases = (
        ("Unchanged, non-material or duplicate", "durable publication or silence", "no wake"),
        ("Material dependency; known owner with sufficient authority", "direct scoped message", "no coordinator relay"),
        ("Materially blocked acceptance property beyond sender boundary", "Promptly escalate", "even while independent work remains"),
        ("Genuinely non-delegable user decision", "existing authorized coordinator or user-facing role", "User Intervention Necessity Test"),
    )
    for case, route, boundary in cases:
        row = next((line for line in table.splitlines() if line.startswith("|") and case in line), "")
        assert route in row and boundary in row, (case, row)
    for phrase in (
        "dependency-relevant milestone", "no actionable acknowledgment",
        "conflicting owners", "failed or abandoned dependency", "resource or priority collision",
        "same unresolved handoff without material progress", "affected acceptance property",
        "contract/pin", "observed evidence", "decision/action", "delivery impact",
        "consumer", "provider", "not only `GOAL_BLOCKED`",
        "actual safety, deadline or critical-path impact",
        "only the authorized host/runtime", "no fixed wait",
    ):
        assert phrase in table, phrase
    assert "Once the goal is genuinely blocked, record" not in rule
    assert "Suspend only the blocked execution" in rule
    assert "escalate the specific boundary to the existing integration owner" in rule


def test_target_lane_and_journey_verification_economy():
    """Check operative guidance only; not evidence of any product or platform test."""
    planning = t("skills/writing-plans/SKILL.md")
    for phrase in (
        "actual execution owner, target/toolchain, exclusive resources and acceptance ordering",
        "Windows-native feature/UAT and genuinely Linux-specific shared CI",
        "exact output/evidence join when both are required",
        "not a reason to divert native-target work",
        "smallest independently useful real journey or observable failure",
        "retain binding parent acceptance and real dependency joins",
        "actual failing observable first, not a suite count",
    ):
        assert phrase in planning, phrase
    executing = t("skills/executing-plans/SKILL.md")
    assert "At activation, resume or a material lane change" in executing
    assert "#plan-minimal-frontier" in executing
    assert "target-specific runtime/model test that is materially expensive" in executing
    preflight = " ".join(t("skills/executing-plans/references/expensive-artifact-preflight.md").split())
    for phrase in (
        "exact current dependency lock/resolved versions, target OS/architecture",
        "relevant ABI, actual toolchain/runtime and effective capability",
        "Reuse a qualified environment and its evidence",
        "without loading model weights if the question is independent of them",
        "A no-weight probe does not qualify model behavior",
        "hardware-specific optimizations or a verified scoped fallback",
        "a limitation on one target is not a global downgrade decision",
        "Retain the required functional outcome and protected limits",
        "Do not make this a full machine inventory",
    ):
        assert phrase in preflight, phrase
    via = t("docs/verification-impact-analysis-v1.md")
    for phrase in (
        "consecutive operations or interruption/recovery",
        "discriminating sequence on the actual required scope",
        "observed state/effect and affected safety invariants",
        "Separate isolated component passes or high test counts cannot prove",
        "not a universal repeated-run quota",
    ):
        assert phrase in via, phrase


if __name__ == '__main__':
    test_contract()
    test_plan_integration_authority_contract()
    test_plan_completion_requires_retirement_evidence()
    test_single_executor_source_contract()
    test_resumable_execution_economy_contract()
    test_evidence_earning_retry_and_decision_boundary_recovery()
    test_dependency_applicability_guidance()
    test_dependency_projection_boundaries()
    test_attention_isolation_guidance()
    test_native_dependency_cli_guidance()
    test_development_release_boundary_guidance()
    test_functional_acceptance_before_packaging_guidance()
    test_cross_boundary_escalation_guidance()
    test_target_lane_and_journey_verification_economy()
    from test_planning_compiler import run_tests
    run_tests()
    print('Continuous execution, single execution and plan integration contract: PASS')
