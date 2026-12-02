from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills" / "systematic-debugging" / "SKILL.md"


def test_container_failure_requires_local_server_regression_before_redeploy():
    source = SKILL.read_text(encoding="utf-8")

    assert "preserve the original container evidence and request identity" in source
    assert "closest equivalent local server path" in source
    assert "a unit test alone is insufficient" in source
    assert "only then perform one coordinated container verification" in source


def test_container_specific_exception_requires_distinguishing_evidence():
    source = SKILL.read_text(encoding="utf-8")

    assert "Skip local-server reproduction only when evidence establishes" in source
    assert "container networking or DNS" in source
    assert "Record that distinguishing evidence" in source
