# Detailed Verification Playbook

Load only the section needed to resolve a specific question left open by the compact skill. [Verification Impact Analysis](../../../docs/verification-impact-analysis-v1.md) owns cadence, incremental evidence and tool-output budgets; this reference does not schedule another E2E campaign.

## Evidence validity

Bind a reused result to the relevant implementation, tests, dependencies, configuration, fixtures, environment and acceptance contract at production time, not merely its reporting time. Use runner/CI/Git metadata already available. If the contract changed, distinguish `EXACT_REUSE`, `PARTIAL_REUSE` and `STALE` where useful; new or strengthened requirements need direct support. Uncertain identity is not a passing result. Live external claims need current observations.

Inspect the assertion's meaning: inputs, expected outcome, oracle, real components, forbidden substitutes and any required repeats/thresholds. A test name, metadata validator or green command list alone does not establish coverage. One run can cover many requirements; reuse its observed outcome and reference relevant assertions only for unresolved questions. Routine successful runs need no separately retained result artifact. Do not manufacture a parallel evidence package.

## Final acceptance and integration

Use established coverage plus the current delta and gap list. Read the original acceptance source when first establishing coverage or resolving change/ambiguity; do not reread every referenced document at each phase. Confirm no required condition is failed or unverified before declaring the goal achieved. An incomplete checkpoint requires targeted reconstruction, not assumed coverage.

Connected journey evidence must exercise the real components on the required shared state, including restart/reopen when specified. Disconnected passing unit tests cannot substitute for it. UI acceptance starts from the actual UI through CDP or its qualified adapter; backend inspection corroborates effects rather than bypassing user actions. Use the [browser lifecycle contract](../../test-driven-development/remote-cdp-browser-lifecycle.md) for the actual required browser/native target and owned cleanup.

Run the consolidated campaign at the integration-ready candidate. A later merge needs affected revalidation only when relevant state changed; preserve valid results instead of starting a second full campaign. Apply [Plan integration and retirement](../../finishing-a-development-branch/references/plan-integration-and-retirement.md) to target contents/reachability, required canonical integration and authorized remote reachability, retained evidence and owned-resource cleanup. A narrower preservation/PR handoff exception must come from actual user/repository authority, not agent-authored plan text.

Keep plan disposition separate from the host goal. A predeclared negative/inconclusive disposition may close that run without establishing the requested outcome. Continue authorized repair/recovery; involve the user only when the User Intervention Necessity Test is met. Never mark complete to satisfy a linter. Retract disproved completion claims and restore editable status to incomplete, noting any host status that cannot be reopened.

## Match the claim

| Claim | Necessary support |
|---|---|
| Tests/build/lint pass | Actual successful result for that scope and valid state |
| Bug fixed | Original defect reproducer/negative control passes after the fix |
| Behavior preserved | Adequate before/after characterization, not artificial RED ritual |
| Architecture implemented | Real-component production wiring, not internal mocks |
| UI goal complete | Required real-UI connected journey and effects on the integrated candidate |
| Delegated work complete | Actual scoped diff and applicable results, not an agent assertion |

A focused result is not full-suite success. Preserve the declared MVL's target user/job, trial inputs, technical/UX measures, feedback, justified improvement, comparable retest and stopping criterion when applicable; do not invent an MVL for maintenance. Automated clicks/screenshots cannot establish measured human benefit.

## Deliverable acceptance across production work

Select the evidence needed for the actual user goal, not a uniform test count. Unit and integration checks are transferable verification concepts; non-code artifacts do not need artificial test suites. UAT tests fitness for use, not merely whether the file opens or the layout looks polished. Establish the intended user, job, medium and material success criteria from the request and authoritative domain specification. Do not invent an audience or change approved content just to satisfy a checklist.

| Deliverable | Unit verification | Integration verification | UAT / fitness for intended use |
|---|---|---|---|
| Software | Focused function/component assertions and domain invariants | Real internal components, interfaces, state and cross-boundary behavior | Actual user entry point, representative task, observable outcome; verify persistence/effects where required |
| Presentation | Facts, numbers, individual text/diagram, typography and rendering | Peer cards, repeated roles, alignment, punctuation convention, sequence, narrative, brand and source consistency | Inspect the integrated rendered deck in audience reading or presentation mode; check whether the intended conclusion, evidence, caveats and next action are understandable without author explanations |
| Document or report | Paragraph, calculation, citation, factual and language checks | Argument, terminology, section relationships, cross-references, tables and source agreement | Read or navigate the final artifact as the intended reader; answer its intended decision or task questions using the actual content and verify that required evidence and limitations are discoverable |
| Spreadsheet | Formulas, inputs, types, units, number formats | References, sheet dependencies, totals, scenarios and calculation consistency | Open the workbook in a compatible calculation environment, exercise representative user inputs, and inspect resulting outputs against the intended decision; disclose recalculation or compatibility limits |
| Design or other artifact | Individual elements, assets and applicable constraints | Composition, repeated elements, shared visual/semantic system and technical compatibility | View or exercise the final artifact in its intended context; check the requested communication or task outcome, not merely source-code or image-file validity |

For a local correction, inspect the repaired element, the affected peer group, the containing composition and any impacted cross-artifact relationships. A fix that removes punctuation from one parallel card while leaving an inconsistent editorial convention in its peers has not completed integration verification. Apply consistent conventions within comparable semantic roles, preserving meaningful exceptions and the authorized edit scope. Domain rules remain with the domain owner; this example is not a universal punctuation rule.

For final UAT, use the integrated candidate and one or more representative user jobs proportionate to material risk. An existing real E2E journey can supply the same evidence; do not run it twice. For static artifacts, an agent can perform a bounded reader-perspective pass using the final rendered or opened artifact; distinguish this from an observed human test. Report the actual basis and unresolved gaps, not a fabricated human approval, usability measurement or audience response. If the request requires actual stakeholder acceptance, record that requirement as pending until observed. Otherwise, do not create a human sign-off prerequisite for ordinary deliverables.

For simple or tightly scoped work, the same observation may establish all relevant layers. Reuse unchanged evidence and recheck only the affected scope after repair. Retain the existing result reference, scoped verdict and material limitations; a new UAT report, matrix, workflow, script or exhaustive checklist is not required unless the user or authoritative contract requires it.

## Required artifacts and records

When the requested deliverable is a human-readable evidence/research artifact, independently inspect its provenance, denominators, limitations, stopping reason and demonstrated versus unproved claims. This does not require an extra report about that inspection. Governance hashes attest to a performed review; recomputing a hash is not reviewing the changed content. Refresh only affected reviewed bindings.

Preserve required product audit, financial/security/replay records and diagnostics needed for unresolved recovery at their existing owner. Apply [Token-Efficient Execution](../../using-superpowers/references/token-efficient-execution.md#2-keep-tool-output-bounded-and-falsifiable): retain executable tests and fixtures, not routine successful-run evidence. Use bounded summaries and inspect deeper only for the current unresolved failure. Stop when the declared claim is sufficiently supported.
