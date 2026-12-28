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

    def test_claim_boundary_contract_routes_from_planning_to_final_verification(self):
        via = (ROOT / "docs/verification-impact-analysis-v1.md").read_text(encoding="utf-8")
        for phrase in (
            "## Claim boundary and acceptance closure", "complete boundary definition",
            "observable acceptance predicate", "material transitive dependencies",
            "explicit exclusions", "negative control", "after the last transformation",
        ):
            self.assertIn(phrase, via)
        laws = (ROOT / "docs/mvl-laws.md").read_text(encoding="utf-8")
        self.assertIn("## V&V-centered systems engineering", laws)
        self.assertIn("verify the system against its specified obligations", laws)
        self.assertIn("validate it against the stakeholder's intended use", laws)
        self.assertIn("complete, consistent functional allocation", laws)
        self.assertIn("every accepted obligation has one primary responsible function", laws)
        self.assertIn("IDEF0/ICOM", laws)
        self.assertIn("Elegant system design", laws)
        self.assertIn("Model-based systems engineering (MBSE)", laws)
        self.assertIn("SysML v2", laws)
        self.assertIn("alternative ranking", via)
        self.assertIn("bidirectional traceability", via)
        anchor = "verification-impact-analysis-v1.md#claim-boundary-and-acceptance-closure"
        self.assertIn(anchor, (SKILLS / "requirements-clarification/references/requirements-workflow.md").read_text(encoding="utf-8"))
        for skill in ("writing-plans", "verification-before-completion", "frontend-design"):
            self.assertIn(anchor, (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8"))

    def test_visual_rendering_contract_covers_reachable_inputs_and_real_output(self):
        text = FRONTEND.read_text(encoding="utf-8")
        for phrase in (
            "Visual Rendering Contract", "entrypoints and component/DOM composition",
            "authored and generated styles", "import order and cascade",
            "theme and token resolution", "actual glyph fonts", "asset identities",
            "locale, viewport, DPI/zoom", "representative states and feature flags",
            "browser/engine and host adapters", "bundling and packaged assets",
            "computed styles and geometry", "interaction and accessibility",
            "explicitly accepted host differences", "source reuse is not rendered parity",
        ):
            self.assertIn(phrase, text)


    def test_cognitive_invariance_routes_verification_and_validation(self):
        ia = (ROOT / "docs/ia-before-ui.md").read_text(encoding="utf-8")
        heading = "### Preserve cognitive invariance across context and state"
        self.assertIn(heading, ia)
        rule = ia.split(heading, 1)[1].split("\n## ", 1)[0]
        for required in (
            "semantic role and meaning", "recognition, understanding and analysis",
            "relative location and hierarchy", "keyboard, focus and action path",
            "content, permissions, risks or task state",
            "necessary safety, accessibility and correctness changes",
            "relearning cost", "Verification:", "Validation:",
            "matched tasks, content and context", "paired", "counterbalanced",
            "accuracy", "time", "search", "misclicks", "relearning", "mental effort",
            "not evidence of human benefit", "no new blanket human approval gate",
        ):
            self.assertIn(required.lower(), rule.lower())
        self.assertIn("#preserve-cognitive-invariance-across-context-and-state",
                      FRONTEND.read_text(encoding="utf-8"))


    def test_material_design_decisions_preserve_semantics_and_verification(self):
        text = FRONTEND.read_text(encoding="utf-8")
        rule = text.split("### Material unspecified design decisions", 1)[1].split("\n## ", 1)[0]
        for phrase in (
            "unspecified taste or design decision with material impact",
            "compare viable alternatives at the decision point",
            "canonical Asimov design principles and existing primitive",
            "correct it before continuing",
            "do not delay normal reversible work",
            "eligibility, possibility, permission, and evidence",
            "must not be turned into execution, guaranteed outcome or authority",
            "only consequential, genuinely unspecified decisions",
            "what you actually checked",
            "Omit decisions already dictated by an explicit rule",
            "do not invent verification evidence",
            "no separate decision ledger, new approval gate or routine design report",
            "not a replacement for actual rendered and interaction V&V",
        ):
            self.assertIn(phrase, rule)

    def test_affected_render_check_detects_unintended_output(self):
        text = FRONTEND.read_text(encoding="utf-8")
        verification = text.split("## Verify the result", 1)[1]
        for phrase in (
            "In the same affected rendered check",
            "unintended visible output at artifact or templating boundaries",
            "literal escapes, code-fence markers, or debug copy",
            "correct it at the originating boundary",
            "DOM or geometry pass alone is not evidence of visual output cleanliness",
        ):
            self.assertIn(phrase, verification)

    def test_local_markdown_links_resolve(self):
        for link in re.findall(r"\]\(([^)]+)\)", FRONTEND.read_text(encoding="utf-8")):
            if link.startswith(("https:", "http:", "#")):
                continue
            target = (FRONTEND.parent / link.split("#")[0]).resolve()
            self.assertTrue(target.is_relative_to(ROOT), link)
            self.assertTrue(target.is_file(), link)


if __name__ == "__main__":
    unittest.main()
