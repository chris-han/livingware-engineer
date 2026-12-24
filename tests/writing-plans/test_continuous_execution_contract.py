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
 assert "Only non-plan work without a delegated integration action uses the menu below" in finish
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


if __name__ == '__main__':
    test_contract()
    test_plan_integration_authority_contract()
    test_plan_completion_requires_retirement_evidence()
    test_single_executor_source_contract()
    test_resumable_execution_economy_contract()
    print('Continuous execution, single execution and plan integration contract: PASS')
