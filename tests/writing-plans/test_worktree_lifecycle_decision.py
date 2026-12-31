"""Deterministic owner-bound worktree disposition regression, no actual cleanup."""
import copy
import importlib.util
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "lifecycle", ROOT / "skills/using-git-worktrees/scripts/worktree_lifecycle_decision.py")
L = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(L)


def fixture():
    identity = dict(task_ref="task", owner_ref="owner", group_ref="group",
                    repository_root="/repo", common_dir="/repo/.git",
                    worktree_path="/repo/.worktrees/task", branch="topic",
                    base_commit="a" * 40, execution_commit="b" * 40,
                    child_pins={"child": "c" * 40})
    record = dict(identity=identity, cleanup_authorized=True, outcome="success",
                  intent="retire", branch_policy="delete_integrated")
    evidence = dict(identity=copy.deepcopy(identity), **{key: True for key in L.REQUIRED_TRUE},
                    registered=True, path_exists=True, integration_verified=True,
                    handoff_accepted=True, branch_unused=True, branch_target_reachable=True,
                    remote_checkpoint_verified=True)
    return record, evidence


def test_terminal_dispositions():
    for outcome in ("success", "abort", "cancel", "failed", "handoff"):
        record, evidence = fixture()
        record["outcome"] = outcome
        result = L.decide(record, evidence)
        assert result["action"] == "NORMAL_REMOVE_ELIGIBLE"
        assert result["branch"] == "PRESERVE"
        evidence.update(registered=False, path_exists=False, removal_readback=True)
        result = L.decide(record, evidence)
        assert result["action"] == "VERIFY_RETIRED"
        assert result["branch"] == ("NORMAL_DELETE_ELIGIBLE" if outcome == "success" else "PRESERVE")


def test_unknown_active_stale_failed_closed():
    for outcome in ("active", "recoverable_failure", "unknown", None, []):
        record, evidence = fixture()
        record["outcome"] = outcome
        assert L.decide(record, evidence)["action"] == "HOLD"
    for key in L.REQUIRED_TRUE + ("integration_verified",):
        for value in (False, None, "true"):
            record, evidence = fixture()
            evidence[key] = value
            assert L.decide(record, evidence)["action"] == "HOLD", key
    for key in L.IDENTITY:
        record, evidence = fixture()
        evidence["identity"][key] = "other"
        assert L.decide(record, evidence)["action"] == "HOLD", key
    record, evidence = fixture()
    record["cleanup_authorized"] = False
    assert L.decide(record, evidence)["action"] == "HOLD"


def test_handoff_retention_absence_and_branch_order():
    record, evidence = fixture()
    record["outcome"] = "handoff"
    evidence["handoff_accepted"] = False
    assert L.decide(record, evidence)["action"] == "HOLD"
    record["intent"] = "preserve"
    assert L.decide(record, evidence)["action"] == "PRESERVE"
    record, evidence = fixture()
    evidence["registered"] = False
    assert L.decide(record, evidence)["action"] == "HOLD"
    evidence["path_exists"] = False
    assert L.decide(record, evidence)["action"] == "HOLD"
    evidence["removal_readback"] = True
    evidence["branch_unused"] = False
    assert L.decide(record, evidence)["branch"] == "PRESERVE"
    record["outcome"] = "retired"
    assert L.decide(record, evidence)["action"] == "VERIFY_RETIRED"
    assert L.decide(record, evidence)["branch"] == "PRESERVE"
    evidence.update(registered=True, path_exists=True)
    assert L.decide(record, evidence)["action"] == "HOLD"



def test_source_handoff_requires_actual_remote_delivery():
    record, evidence = fixture()
    record["outcome"] = "handoff"
    # Old local-only/ACK payload must not qualify a source handoff for removal.
    evidence.pop("remote_checkpoint_verified")
    assert evidence["handoff_accepted"] and evidence["checkpoint_reachable"]
    assert L.decide(record, evidence)["action"] == "HOLD"
    for value in (False, None, "true"):
        evidence["remote_checkpoint_verified"] = value
        assert L.decide(record, evidence)["action"] == "HOLD"
    record["intent"] = "preserve"
    assert L.decide(record, evidence)["action"] == "PRESERVE"
    record["intent"] = "retire"
    evidence["remote_checkpoint_verified"] = True
    assert L.decide(record, evidence)["action"] == "NORMAL_REMOVE_ELIGIBLE"
    evidence["handoff_accepted"] = False
    assert L.decide(record, evidence)["action"] == "HOLD"
    evidence["handoff_accepted"] = True
    record["handoff_kind"] = "evidence_only"
    evidence.pop("remote_checkpoint_verified")
    assert L.decide(record, evidence)["action"] == "NORMAL_REMOVE_ELIGIBLE"
    record["handoff_kind"] = "unknown"
    assert L.decide(record, evidence)["action"] == "HOLD"


def test_actual_git_source_handoff_local_ref_is_not_remote():
    # A disposable private local bare remote is an actual Git transport fixture.
    with tempfile.TemporaryDirectory(prefix="livingware-git-handoff-") as temp:
        root = Path(temp) / "sender"; remote = Path(temp) / "remote.git"
        recipient = Path(temp) / "recipient"; work = Path(temp) / "worktree"
        root.mkdir()
        def git(*args, cwd=root):
            return subprocess.check_output(["git", "-C", str(cwd), *args], text=True).strip()
        git("init", "-q", "-b", "main")
        git("config", "user.email", "fixture@example.invalid")
        git("config", "user.name", "Fixture")
        (root / "base.txt").write_text("base")
        git("add", "base.txt"); git("commit", "-qm", "base")
        base = git("rev-parse", "HEAD")
        git("init", "--bare", "-q", str(remote))
        git("remote", "add", "origin", str(remote))
        git("push", "-q", "origin", "main")
        git("worktree", "add", "-qb", "handoff", str(work), base)
        (work / "source.txt").write_text("authorized synthetic incomplete source")
        git("add", "source.txt", cwd=work); git("commit", "-qm", "checkpoint", cwd=work)
        tip = git("rev-parse", "HEAD", cwd=work)
        record, evidence = fixture()
        record["identity"].update(repository_root=str(root.resolve()), common_dir=str((root / ".git").resolve()),
                                  worktree_path=str(work.resolve()), branch="handoff",
                                  base_commit=base, execution_commit=tip, child_pins={})
        record["outcome"] = "handoff"
        evidence["identity"] = copy.deepcopy(record["identity"])
        evidence["remote_checkpoint_verified"] = bool(git("ls-remote", "origin", "refs/heads/handoff"))
        assert not evidence["remote_checkpoint_verified"]
        assert L.decide(record, evidence)["action"] == "HOLD"
        git("push", "-q", "origin", "handoff", cwd=work)
        remote_ref = git("ls-remote", "origin", "refs/heads/handoff").split()[0]
        assert remote_ref == tip
        recipient.mkdir()
        git("init", "-q", cwd=recipient)
        git("fetch", "-q", str(remote), "refs/heads/handoff", cwd=recipient)
        assert git("rev-parse", "FETCH_HEAD", cwd=recipient) == tip
        assert git("rev-parse", "FETCH_HEAD^{tree}", cwd=recipient) == git("rev-parse", "HEAD^{tree}", cwd=work)
        evidence["remote_checkpoint_verified"] = True
        # The fixture explicitly accepts only after actual recipient fetch and readback.
        evidence["handoff_accepted"] = True
        assert L.decide(record, evidence)["action"] == "NORMAL_REMOVE_ELIGIBLE"
        assert git("rev-parse", "refs/heads/main") == base  # no forced main integration

def test_blank_and_aliased_identity_holds():
    def check(**changes):
        record, evidence = fixture()
        record["identity"].update(changes)
        evidence["identity"] = copy.deepcopy(record["identity"])
        return L.decide(record, evidence)["action"]
    assert check(owner_ref="   ") == "HOLD"
    assert check(branch="   ") == "HOLD"
    assert check(child_pins={"   ": "c" * 40}) == "HOLD"
    assert check(worktree_path="/repo/.") == "HOLD"
    assert check(worktree_path="/repo/../repo") == "HOLD"
    assert check(repository_root=r"C:\Repo", common_dir=r"C:\Repo\.git", worktree_path=r"c:\repo") == "HOLD"
    assert check(repository_root="C:/Repo", common_dir="C:/Repo/.git", worktree_path=r"c:\repo") == "HOLD"
    assert check(repository_root="C:/Repo", common_dir="C:/Repo/.git", worktree_path="/repo") == "HOLD"
    assert check(repository_root="C:/Repo", common_dir="C:/Repo/.git", worktree_path="//?/C:/Repo") == "HOLD"
    assert check(repository_root=r"C:\Repo", common_dir=r"C:\Repo\.git", worktree_path=r"C:\Repo\.worktrees\task") == "NORMAL_REMOVE_ELIGIBLE"
    assert check(repository_root="C:/Repo", common_dir="C:/Repo/.git", worktree_path="C:/Repo/.worktrees/task") == "NORMAL_REMOVE_ELIGIBLE"
    assert check(worktree_path="/repo/worktrees/task") == "NORMAL_REMOVE_ELIGIBLE"


def test_actual_git_ignored_checkpoint_and_normal_removal():
    # Everything created in this fixture is synthesized and owned by the test.
    with tempfile.TemporaryDirectory(prefix="livingware-lifecycle-") as temp:
        root = Path(temp) / "repo"
        root.mkdir()
        work = Path(temp) / "owned-worktree"
        def git(*args, cwd=root):
            return subprocess.check_output(["git", "-C", str(cwd), *args], text=True).strip()
        git("init", "-q", "-b", "main")
        git("config", "user.email", "fixture@example.invalid")
        git("config", "user.name", "Fixture")
        (root / ".gitignore").write_text("evidence.txt\n")
        git("add", ".gitignore")
        git("commit", "-qm", "base")
        base = git("rev-parse", "HEAD")
        git("worktree", "add", "-qb", "topic", str(work), base)
        (work / "source.txt").write_text("synthetic\n")
        git("add", "source.txt", cwd=work)
        git("commit", "-qm", "change", cwd=work)
        tip = git("rev-parse", "HEAD", cwd=work)
        (work / "evidence.txt").write_bytes(b"unique fixture")
        assert git("status", "--porcelain", cwd=work) == ""
        assert git("ls-files", "--others", "--ignored", "--exclude-standard", cwd=work) == "evidence.txt"
        record, evidence = fixture()
        record["identity"].update(repository_root=str(root.resolve()),
                                  common_dir=str((root / ".git").resolve()),
                                  worktree_path=str(work.resolve()), base_commit=base,
                                  execution_commit=tip, child_pins={})
        evidence["identity"] = copy.deepcopy(record["identity"])
        record["outcome"] = "cancel"
        evidence["unique_evidence_safe"] = False
        assert L.decide(record, evidence)["action"] == "HOLD"
        preserved = Path(temp) / "preserved-evidence"
        preserved.write_bytes((work / "evidence.txt").read_bytes())
        assert preserved.read_bytes() == (work / "evidence.txt").read_bytes()
        assert git("rev-parse", "refs/heads/topic") == tip
        evidence["unique_evidence_safe"] = True
        assert L.decide(record, evidence)["action"] == "NORMAL_REMOVE_ELIGIBLE"
        # Ordinary Git removal can delete ignored data: only now may this
        # isolated test remove the synthetic tree after actual backup readback.
        git("worktree", "remove", str(work))
        assert not work.exists()
        assert str(work) not in git("worktree", "list", "--porcelain")
        assert git("rev-parse", "refs/heads/topic") == tip
        evidence.update(registered=False, path_exists=False, removal_readback=True)
        assert L.decide(record, evidence)["branch"] == "PRESERVE"
        assert preserved.read_bytes() == b"unique fixture"

def test_owner_skill_links_and_no_forced_branch():
    target = "worktree-lifecycle.md"
    using = (ROOT / "skills/using-git-worktrees/SKILL.md").read_text()
    finishing = (ROOT / "skills/finishing-a-development-branch/SKILL.md").read_text()
    executing = (ROOT / "skills/executing-plans/SKILL.md").read_text()
    verification = (ROOT / "skills/verification-before-completion/SKILL.md").read_text()
    for text in (using, finishing, executing, verification):
        assert target in text
    assert "git branch -D" not in finishing
    assert "git worktree remove --force" not in finishing
    # Source transfer is not evidence-only retirement; the installed entries
    # carry the operational cue and the owning reference states the exception.
    for text in (using, executing):
        assert "#git-first-source-handoff" in text
    rule = (ROOT / "skills/using-git-worktrees/references/worktree-lifecycle.md").read_text()
    section = rule.split("## Git-first source handoff", 1)[1].split("## Terminal dispositions", 1)[0]
    for phrase in ("authorized remote", "recipient fetches", "explicitly accepts",
                   "not remote delivery", "REMOTE_DELIVERY_PENDING",
                   "retain the sender", "evidence-only", "do not require a source push"):
        assert phrase in section, phrase


if __name__ == "__main__":
    test_terminal_dispositions()
    test_unknown_active_stale_failed_closed()
    test_handoff_retention_absence_and_branch_order()
    test_source_handoff_requires_actual_remote_delivery()
    test_actual_git_source_handoff_local_ref_is_not_remote()
    test_blank_and_aliased_identity_holds()
    test_actual_git_ignored_checkpoint_and_normal_removal()
    test_owner_skill_links_and_no_forced_branch()
    print("8 worktree lifecycle decision and routing tests passed")
