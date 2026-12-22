# Detailed Playbook

This reference preserves the expanded workflow guidance. Load it only when the compact root contract is insufficient for the current risk/complexity.

# Systematic Debugging

## Lifecycle Boundary

**Entry:** an observed failure is still unexplained. **Exit:** root cause and affected behavior are sufficiently established, or diagnosis-only work is complete. Once exited, stop carrying this workflow forward. If implementation is authorized, the next task may match TDD; if a completion claim is imminent without a code change, it may match verification. Re-enter debugging only when new evidence makes the failure unexplained again.

## Investigation depth

Establish the cause before selecting a fix. Use the relevant parts of this reference for uncertainty that remains after direct inspection. Existing error output, a reliable reproduction or a current verified diagnosis can already establish the needed evidence. Phase headings help locate guidance and add no required handoff.

### Phase 1: Root Cause Investigation

**BEFORE attempting ANY fix:**

1. **Read Error Messages Carefully**
   - Don't skip past errors or warnings
   - They often contain the exact solution
   - Read stack traces completely
   - Note line numbers, file paths, error codes

2. **Reproduce Consistently**
   - Can you trigger it reliably?
   - What are the exact steps?
   - Does it happen every time?
   - If not reproducible → gather more data, don't guess

3. **Check Recent Changes**
   - What changed that could cause this?
   - Git diff, recent commits
   - New dependencies, config changes
   - Environmental differences

4. **Gather Evidence at Unresolved Boundaries**

   **WHEN system has multiple components (CI → build → signing, API → service → database):**

   Start with existing logs, traces, and observable outputs. Add temporary
   diagnostics only at boundaries where current evidence cannot distinguish the
   remaining hypotheses; do not instrument every component by default.

   Diagnostics must not print secret values or dump the environment. For secrets,
   record only a redacted presence/absence signal:
   ```
   For each unresolved boundary:
     - Identify the specific value or state needed to distinguish hypotheses
     - Capture the smallest safe signal at entry and exit
     - For secrets, record only PRESENT or ABSENT

   Run once to gather evidence showing WHERE it breaks
   THEN analyze evidence to identify failing component
   THEN investigate that specific component
   ```

   **Example (multi-layer system):**
   ```bash
   # Layer 1: Workflow
   if [ -n "${IDENTITY:-}" ]; then
     echo "IDENTITY_PRESENT=PRESENT"
   else
     echo "IDENTITY_PRESENT=ABSENT"
   fi

   # Layer 2: Build script
   if [ -n "${IDENTITY:-}" ]; then
     echo "IDENTITY_PRESENT=PRESENT"
   else
     echo "IDENTITY_PRESENT=ABSENT"
   fi

   # Layer 3: Signing script
   echo "=== Keychain state: ==="
   security list-keychains
   security find-identity -v

   # Layer 4: Actual signing
   codesign --sign "$IDENTITY" --verbose=4 "$APP"
   ```

   **This reveals:** Which layer fails (secrets → workflow ✓, workflow → build ✗)

5. **Trace Data Flow**

   **WHEN error is deep in call stack:**

   See `root-cause-tracing.md` in this directory for the complete backward tracing technique.

   **Quick version:**
   - Where does bad value originate?
   - What called this with bad value?
   - Keep tracing up until you find the source
   - Fix at source, not at symptom

6. **Separate Browser Layout From Capture State**

   **WHEN a real-browser screenshot disagrees with DOM geometry:**

   - Do not change CSS yet. Equality between the document right edge and `innerWidth` proves only that the app fills the current CSS viewport.
   - On the same target, compare in-page viewport/rectangle values, protocol-level `Page.getLayoutMetrics`, and the screenshot's actual pixel dimensions.
   - Inspect per-origin site zoom, active CDP targets, and stale Node/Playwright/Puppeteer clients that may own an emulation override.
   - Change one variable at a time. Terminate only a proven stale owner; never broadly kill browser or automation processes.
   - When a Windows-host Chrome endpoint is reachable from WSL, diagnose and clean up through WSL/CDP. Do not invoke PowerShell merely because Chrome runs on Windows.
   - Use a fixture-owned page and unconditional cleanup. Clear owned device-metrics overrides, detach sessions, close only owned pages, and disconnect the client.

   Read [../../test-driven-development/remote-cdp-browser-lifecycle.md](../../test-driven-development/remote-cdp-browser-lifecycle.md) for the shared-browser lifecycle contract.

### Phase 2: Pattern Analysis

**Find the pattern before fixing:**

1. **Find Working Examples**
   - Locate similar working code in same codebase
   - What works that's similar to what's broken?

2. **Compare Against References**
   - If implementing pattern, read reference implementation COMPLETELY
   - Don't skim - read every line
   - Understand the pattern fully before applying

3. **Identify Differences**
   - What's different between working and broken?
   - List every difference, however small
   - Don't assume "that can't matter"

4. **Understand Dependencies**
   - What other components does this need?
   - What settings, config, environment?
   - What assumptions does it make?

### Phase 3: Hypothesis and Testing

**Scientific method:**

1. **Form Single Hypothesis**
   - State clearly: "I think X is the root cause because Y"
   - Write it down
   - Be specific, not vague

2. **Test Minimally**
   - Make the SMALLEST possible change to test hypothesis
   - One variable at a time
   - Don't fix multiple things at once

3. **Verify Before Continuing**
   - Did it work? Yes → Phase 4
   - Didn't work? Form NEW hypothesis
   - DON'T add more fixes on top

4. **When You Don't Know**
   - Say "I don't understand X"
   - Don't pretend to know
   - Ask for help
   - Research more

### Phase 4: Correction after diagnosis

- Keep the smallest reliable reproduction or existing evidence that distinguishes the defect. Use the [verification and test triage](../../test-driven-development/SKILL.md) for an authorized fix. Add a permanent regression only when needed to distinguish the defect or satisfy the governing contract.
- Correct the established cause. Reuse current evidence and verify changed behavior or missing coverage. Group independently understood fixes only when the tests still distinguish the relevant outcomes.
- If a fix fails, revisit the hypothesis it invalidated. Check reproduction, dependencies, shared state and the affected boundary before selecting another safe probe. Reopen architecture only when evidence challenges an accepted property or the existing mechanism cannot meet the requirement. A failed-attempt count adds no decision or authority.
- Keep diagnosis-only work within its selected scope. Escalate a protected change or material user-owned decision only when existing authority cannot cover it.

Pause the specific change when you cannot distinguish likely causes, when symptoms move across a boundary, or when verification would alter shared state. Continue independent work. For rendering/capture discrepancies, inspect the same target's geometry and automation state before changing CSS or switching hosts. Preserve shared profile and viewport state.

## Quick Reference

| Phase | Key Activities | Success Criteria |
|-------|---------------|------------------|
| **1. Root Cause** | Read errors, reproduce, check changes, gather evidence | Understand WHAT and WHY |
| **2. Pattern** | Find working examples, compare | Identify differences |
| **3. Hypothesis** | Form theory, test minimally | Confirmed or new hypothesis |
| **4. Implementation** | Reuse or add a discriminating check, fix, verify | Bug resolved, tests pass |

## When Process Reveals "No Root Cause"

If systematic investigation reveals issue is truly environmental, timing-dependent, or external:

1. You've completed the process
2. Document what you investigated
3. Implement appropriate handling (retry, timeout, error message)
4. Add monitoring/logging for future investigation

**But:** 95% of "no root cause" cases are incomplete investigation.

## Supporting Techniques

These techniques are part of systematic debugging and available in this directory:

- **`root-cause-tracing.md`** - Trace bugs backward through call stack to find original trigger
- **`defense-in-depth.md`** - Add validation at multiple layers after finding root cause
- **`condition-based-waiting.md`** - Replace arbitrary timeouts with condition polling
