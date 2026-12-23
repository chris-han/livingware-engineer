---
name: frontend-design
description: Design or repair user-facing software against its existing product, interaction and design-system contracts. Use for material user journeys, shared UI components, or visual regressions that need rendered verification; not routine frontend wiring.
---

# Native frontend design

Use the project's approved design specification and actual shared components. This is one discoverable skill. No separate design skill, setup command, installer, engine or external playbook is needed.

## Choose the workflow

- **Bounded repair:** Locate the governing rule and shared implementation. Reproduce the defect in its actual host, theme and state. Restore the invariant at its owner; do not redesign or add per-view overrides. Compare the rendered result and affected peers, then stop.
- **New or materially changed journey:** Identify the user's job, first useful result, inputs, decisions, recovery and handoff. Apply [IA-Before-UI](../../docs/ia-before-ui.md); keep navigation, inspection, mutation and authorization separate. Allocate routine work using Fix → Infer → Recommend → Ask. Record the IA decision in the existing plan/spec only when applicable. Reuse the real shell and components for any interactive UX acceptance; isolate mock state and never treat it as product or permission evidence.
- **Review:** Compare the actual task path and renderer with the binding design. Report actionable differences at their owners and use the same verified artifact instead of starting a separate design phase.

## Semantier project binding

When working on Semantier, locate the current design law at `docs/operational/design.md` in the Runtime checkout and the target repositories' instructions. Read only the active rule and the actual shell, theme provider, semantic tokens, component and caller. A conflicting screenshot, example or old stylesheet does not create a second authority.

- **Asimov owns layout, IA, interaction, icon semantics and shell composition.** Use the existing global left scope/navigation, center task surface and global right Inspector/Chat/Browser as the authoritative hosts. Do not add a page-local drawer. Keep search/filter/sort in the governing work surface; use its footer for presentation controls only where the spec requires it.
- **Hermes owns theme selection, persistence and shared visual tokens.** Workspace and Desktop share presentation ownership and interaction semantics; Local and Cloud differ only where supported capabilities, authorization, or accessible resources differ. Do not introduce parallel components or palettes, host-specific visuals for the same role, or theme-dependent interaction. Keep Voice and Send, focus, pending and disabled states, compact layouts and locale behavior distinct according to their semantics.
- **Evidence continuity:** Preserve stable selected object, exact source/version, return navigation and loading/empty/error recovery. Selection or presentation never grants execution or changes the underlying decision. Do not claim legal authority, cognitive relief or other outcome improvement without independent evidence.
- For applicable regional patterns, open [Asimov alignment](references/asimov-alignment.md); consult [corner geometry](references/corner-geometry.md), [IA/UX principles](references/ia-ux-principles.md), [affected checks](references/ia-ux-checklist.md) and [IA/UX source evidence](references/ia-ux-evidence.md) only where they change a decision. Other projects retain their own design authority.

## Verify the result

Use actual running UI and the existing test entrypoint. Check the changed control, its containing layout and affected peer surfaces from observed DOM/rendered behavior. Verify relevant keyboard/focus, responsive layout, theme, navigation and task recovery; batch these checks. Use [Verification Impact Analysis](../../docs/verification-impact-analysis-v1.md) to choose affected checks, and reuse valid evidence. A material connected journey needs a real browser or native product-path check; browser evidence does not qualify Windows Desktop. If a target cannot be exercised, report that precise gap rather than implying coverage.

When affected hosts or execution owners expose the same user journey, use one shared rendered parity assertion with matched theme, locale, viewport, and representative state. Include the real in-place owner switch if supported: retain the destination and keyboard behavior, release the previous owner's detail, show new-owner loading without blocking interaction, then verify that owner's genuine records. Exact permissions or data do not have to match, and a source preview does not qualify a shipped package.
