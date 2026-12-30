#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "package-codex-plugin.sh"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"  [PASS] {message}")


def portable_env(tmp: Path) -> dict[str, str]:
    bindir = tmp / "portable-bin"
    bindir.mkdir()
    for name in ("bash", "python3", "git"):
        target = shutil.which(name)
        if not target:
            raise AssertionError(f"required test prerequisite missing: {name}")
        (bindir / name).symlink_to(target)
    env = os.environ.copy()
    env["PATH"] = str(bindir)
    return env


def write_metadata_fixture(root: Path) -> None:
    for skill in sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file()):
        dst = root / "skills" / skill / "agents" / "openai.yaml"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(
            f'interface:\n  display_name: "{skill}"\n  short_description: "Fixture metadata for {skill}"\n'
        )


def run_package(env: dict[str, str], metadata: Path, output: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(SCRIPT), "--allow-dirty", "--metadata-source", str(metadata), "--output", str(output), *extra],
        cwd=ROOT, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )


def zip_paths(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as zf:
        return sorted(n.rstrip("/") for n in zf.namelist() if n.rstrip("/"))


def tar_paths(path: Path) -> list[str]:
    with tarfile.open(path, "r:gz") as tf:
        return sorted(m.name.rstrip("/") for m in tf.getmembers() if m.name.rstrip("/"))


def main() -> int:
    print("Codex package archive portability tests")
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        env = portable_env(tmp)
        require(shutil.which("jq", path=env["PATH"]) is None, "test PATH excludes jq")
        require(shutil.which("unzip", path=env["PATH"]) is None, "test PATH excludes unzip")
        require(shutil.which("zip", path=env["PATH"]) is None, "test PATH excludes zip CLI")
        require(shutil.which("tar", path=env["PATH"]) is None, "test PATH excludes tar CLI")
        require(shutil.which("shasum", path=env["PATH"]) is None, "test PATH excludes shasum")

        metadata = tmp / "metadata"
        write_metadata_fixture(metadata)
        out_zip = tmp / "livingware.zip"
        result = run_package(env, metadata, out_zip)
        require(result.returncode == 0, f"package script succeeds with bash + git + python3 only\n{result.stdout}")
        require(out_zip.is_file(), "package script writes ZIP archive")
        require("Format:  zip" in result.stdout, "package script reports ZIP format")
        require("SHA-256:" in result.stdout, "package script reports SHA-256")

        paths = zip_paths(out_zip)
        require(".codex-plugin/plugin.json" in paths, "archive includes Codex manifest")
        require("skills/brainstorming/SKILL.md" in paths, "archive includes skills")
        requirements_contract = "skills/requirements-clarification/references/requirements-workflow.md"
        require(requirements_contract in paths, "archive includes the shared requirements contract")
        ia_references = [
            f"skills/frontend-design/references/ia-ux-{name}.md"
            for name in ("principles", "checklist", "evidence")
        ]
        require(all(path in paths for path in ia_references), "archive includes the complete IA/UX reference package")
        policy_path = "skills/finishing-a-development-branch/references/plan-integration-and-retirement.md"
        require(policy_path in paths, "archive includes the shared plan integration policy")
        artifact_preflight_paths = [
            "skills/executing-plans/references/expensive-artifact-preflight.md",
            "skills/executing-plans/scripts/expensive_run_preflight.py",
        ]
        require(all(path in paths for path in artifact_preflight_paths), "archive includes the expensive artifact preflight contract and helper")
        research_services = "skills/research-methodology/references/research-services.md"
        require(research_services in paths, "archive includes the shared research-service contract")
        require("skills/brainstorming/agents/openai.yaml" in paths, "archive includes OpenAI metadata")
        probe_paths = ["tests/codex/probe-isolation.sh", "tests/codex/verify-windows-probe.ps1", "tests/codex/live-progressive-skill-probe.sh", "tests/codex/live-ia-via-mvl-probe.sh", "tests/eval-skills/live-skill-runtime-eval.sh", "scripts/compile-live-skill-eval.py", "package.json"]
        require(all(p in paths for p in probe_paths), "archive includes isolated probes, callers, and runtime dependencies")
        allowed_source_paths = set(probe_paths) | {"scripts/update-installed-codex-plugin.sh", "tests/codex", "tests/eval-skills"}
        require(not any((p.startswith(("tests/", "docs/", "scripts/")) and p not in allowed_source_paths) for p in paths), "archive excludes other source-only paths")

        require(not any(p.startswith(("skills/subagent-driven-development/", "skills/dispatching-parallel-agents/")) for p in paths), "archive omits retired orchestration skills")
        removed_prefixes = ("skills/hyperframes", "skills/media-use/", "skills/impeccable/",
                            "skills/HYPERFRAMES-", "skills/writing-skills/")
        require(not any(p.startswith(removed_prefixes) for p in paths),
                "core archive omits retired vendor and skill-authoring assets")
        require("skills/frontend-design/SKILL.md" in paths, "core archive has one native UI entry")

        with zipfile.ZipFile(out_zip) as zf:
            require(all(zf.read(path) == (ROOT / path).read_bytes() for path in probe_paths), "archive preserves probe code and dependencies exactly")
            manifest = json.loads(zf.read(".codex-plugin/plugin.json"))
            require(zf.read(policy_path) == (ROOT / policy_path).read_bytes(), "archive preserves the canonical integration policy exactly")
            require(all(zf.read(path) == (ROOT / path).read_bytes() for path in artifact_preflight_paths), "archive preserves the expensive artifact preflight contract and helper exactly")
            installed_helper = tmp / "installed-expensive-run-preflight.py"
            installed_helper.write_bytes(zf.read(artifact_preflight_paths[1]))
            preflight = subprocess.run([sys.executable, str(installed_helper)], input="{}", text=True, capture_output=True)
            require(preflight.returncode == 2 and json.loads(preflight.stdout)["action"] == "HOLD", "packaged preflight entry fails closed without verified projection")
            require(zf.read(requirements_contract) == (ROOT / requirements_contract).read_bytes(), "archive preserves the shared requirements contract exactly")
            require(
                zf.read(research_services) == (ROOT / research_services).read_bytes(),
                "archive preserves research-service guidance and source evidence exactly",
            )
            require(
                all(zf.read(path) == (ROOT / path).read_bytes() for path in ia_references),
                "archive preserves IA/UX principles, checks and source evidence exactly",
            )
            require(manifest["name"] == "livingware-engineer", "archive preserves plugin identity")
            require(manifest["version"] == json.loads((ROOT / "package.json").read_text())["version"], "archive preserves current version")
            require({i.date_time for i in zf.infolist()} == {(1980, 1, 1, 0, 0, 0)}, "ZIP timestamps are deterministic")
            mode = (zf.getinfo("skills/systematic-debugging/find-polluter.sh").external_attr >> 16) & 0o777
            require(mode & stat.S_IXUSR != 0, "ZIP preserves executable script mode")

        out_tar = tmp / "livingware.tar.gz"
        tar_result = run_package(env, metadata, out_tar, "--format", "tar.gz")
        require(tar_result.returncode == 0, f"package script writes tar.gz with bash + git + python3 only\n{tar_result.stdout}")
        require("Format:  tar.gz" in tar_result.stdout, "package script reports tar.gz format")
        require(tar_paths(out_tar) == paths, "ZIP and tar.gz contain identical paths")
        with tarfile.open(out_tar, "r:gz") as tf:
            require({m.mtime for m in tf.getmembers()} == {0}, "tar.gz timestamps are deterministic")
            task = tf.getmember("skills/systematic-debugging/find-polluter.sh")
            require(task.mode & stat.S_IXUSR != 0, "tar.gz preserves executable script mode")

        # A newly added skill can ship its own metadata before prior external
        # metadata archives know about it.
        new_skill_metadata = "skills/requirements-clarification/agents/openai.yaml"
        (metadata / new_skill_metadata).unlink()
        from_owned_metadata = tmp / "from-owned-metadata.zip"
        owned_result = run_package(env, metadata, from_owned_metadata)
        require(owned_result.returncode == 0, f"package accepts repo-owned metadata for a new skill\n{owned_result.stdout}")
        with zipfile.ZipFile(from_owned_metadata) as zf:
            require(zf.read(new_skill_metadata) == (ROOT / new_skill_metadata).read_bytes(), "archive preserves repo-owned metadata when external metadata is absent")

        missing_metadata = metadata / "skills/brainstorming/agents/openai.yaml"
        saved_metadata = missing_metadata.read_bytes()
        missing_metadata.unlink()
        missing_result = run_package(env, metadata, tmp / "missing-metadata.zip")
        require(missing_result.returncode != 0 and "metadata source is incomplete" in missing_result.stdout, "package rejects skills with neither external nor repo-owned metadata")
        missing_metadata.write_bytes(saved_metadata)

        metadata_zip = tmp / "metadata.zip"
        with zipfile.ZipFile(metadata_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(metadata.rglob("*")):
                if p.is_file():
                    zf.write(p, p.relative_to(metadata).as_posix())
        from_zip = tmp / "from-metadata-zip.zip"
        zip_source_result = run_package(env, metadata_zip, from_zip)
        require(zip_source_result.returncode == 0, "package script accepts ZIP metadata source without unzip")
        require(zip_paths(from_zip) == paths, "ZIP metadata source preserves archive path contract")

        metadata_tar = tmp / "metadata.tar.gz"
        with tarfile.open(metadata_tar, "w:gz") as tf:
            for p in sorted(metadata.rglob("*")):
                tf.add(p, arcname=p.relative_to(metadata).as_posix())
        from_tar = tmp / "from-metadata-tar.zip"
        tar_source_result = run_package(env, metadata_tar, from_tar)
        require(tar_source_result.returncode == 0, "package script accepts tar.gz metadata source without tar CLI")
        require(zip_paths(from_tar) == paths, "tar.gz metadata source preserves archive path contract")

    print("All Codex package portability tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
