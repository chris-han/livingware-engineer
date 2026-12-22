"""Native UI workflow: one entry, local ownership, rendered acceptance."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
FRONTEND = SKILLS / "frontend-design" / "SKILL.md"


class NativeFrontendSkillTests(unittest.TestCase):
    def test_one_entry_with_no_external_design_runtime(self):
        text = FRONTEND.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^name: frontend-design$")
        for directory in ("impeccable", "asimov-ui-design"):
            self.assertFalse((SKILLS / directory).exists(), directory)
        self.assertNotIn("impeccable", text.lower())
        self.assertNotIn("allowed-tools", text.lower())

    def test_scope_and_current_authorities(self):
        text = FRONTEND.read_text(encoding="utf-8")
        for phrase in (
            "Bounded repair", "New or materially changed journey", "IA-Before-UI",
            "docs/operational/design.md", "Asimov owns layout", "Hermes owns theme",
            "global right Inspector/Chat/Browser", "affected peer surfaces",
            "browser evidence does not qualify Windows Desktop",
        ):
            self.assertIn(phrase, text)

    def test_local_markdown_links_resolve(self):
        for link in re.findall(r"\]\(([^)]+)\)", FRONTEND.read_text(encoding="utf-8")):
            if link.startswith(("https:", "http:", "#")):
                continue
            target = (FRONTEND.parent / link.split("#")[0]).resolve()
            self.assertTrue(target.is_relative_to(ROOT), link)
            self.assertTrue(target.is_file(), link)


if __name__ == "__main__":
    unittest.main()
