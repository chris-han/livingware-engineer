# Shared source and native Windows build isolation

Use this reference when a native Windows build consumes source hosted on another filesystem, including WSL. It supplements workspace isolation; the consuming project's build skill and operator own concrete paths, shell versions, toolchain pins, signing, release targets and commands.

## Source and execution ownership

Keep one maintained source authority. If the existing native toolchain cannot reliably build from that filesystem, use an exact, source-bound temporary local stage. Make code changes at the authoritative source and restage; never turn the execution copy into a second development checkout. Do not require a copy when the complete existing build is already qualified against the shared source.

Keep reusable dependency caches and final artifacts outside disposable source stages. Reuse inputs only when the existing operator validates their source, lockfile, platform and toolchain bindings. A fresh stage does not justify reinstalling tools or rebuilding unchanged dependencies.

## Platform boundary

Distinguish WSL/Linux Bash from native Windows PowerShell. Use each environment's native paths and tools; do not assume drive aliases, Git configuration or installed binaries are shared. PowerShell and file readers can accept UNC paths, but cmd.exe cannot use a UNC working directory. Check the actual child-process path rather than inferring whole-build compatibility from a file-read probe.

The project owns supported PowerShell versions and any legacy Windows module boundary. Inspect that owner before selecting an executable; do not introduce a framework-wide shell version or modify persistent execution policy automatically.

## Cross-platform source-byte invariance

A clean Git status or matching commit ID does not establish identical physical checkout bytes. For shared-source builds, canonical textual inputs should have repository-owned line-ending rules (normally LF via `* text=auto eol=lf`); preserve explicit platform-required endings, encoding, binary and byte-exact exceptions. Apply the policy separately in each independently owned repository, including submodules; parent attributes do not cross gitlinks. Align editor settings with those rules. Inspect existing attributes and nested overrides before changing them.

When line-ending conversion is implicated, inspect the effective native Git configuration and its origin in each target checkout, `git check-attr text eol -- <path>`, `git ls-files --eol -- <path>`, and raw file hashes against the same pinned source or expected composition digest. Filtered Git hashes and normalized textual comparisons cannot qualify byte-exact inputs. A configuration change does not retroactively repair existing checkout bytes. Reconcile only proven affected paths without overwriting local work, and audit any tracked-text normalization separately from functional changes. Never renormalize immutable evidence, signed assets or hash-bound inputs without their owning contract's authority.

Use `core.autocrlf=false` and `core.eol=lf` as native Git defaults where compatible with the project's explicit rules. Persistent configuration changes require the applicable authorization. For build preparation, apply the same defaults through the existing process-scoped configuration owner before checkout, clone, worktree or staging operations. Preserve unrelated inherited Git configuration, account for child processes that clear or override it, and restore the caller's environment. A per-command override does not establish inheritance across the process tree. Verify the existing preparation path or the smallest equivalent native fixture against raw pinned bytes; do not require a complete rebuild, signing or version allocation solely for this check. Do not alter expected hashes to hide unintended conversion.

If a native executable fails through a cross-platform launch boundary, distinguish loader failure from Git configuration, authentication and repository state. Capture the full native exit code; compare direct native execution with the failing invocation using the actual executable, working directory and environment. Reuse the verified native entrypoint and supported maintenance release before adding wrappers or alternate distributions; record version-specific findings in the consuming project, not as universal framework pins. Do not reopen resolved environment work without a changed input or reproduced failure. A missing native executor blocks only the verification or implementation that actually requires it; finish independent authorized work and hand off the exact remaining acceptance check.

## Configuration-scope invariance

Execution scope determines configuration persistence. Development, test, preview, qualification and disposable build environments must not register their executable directories in persistent user or machine PATH, or otherwise mutate shared host configuration merely to launch their own tools. Use absolute executable paths or a process-scoped environment inherited by the intended descendants; keep temporary changes out of unrelated processes and restore caller state when running in a shared shell. An application home or installation-shaped directory is not evidence of authority to change persistent host configuration.

Only an explicitly authorized durable installation may register a stable executable directory in persistent PATH. Reuse the existing installation and execution ownership metadata to decide registration; add an explicit scope option only when the current contract cannot express it. Enforce the same decision at every applicable install, repair, update, migration and launcher-publication owner, including descendant processes. Registration must be idempotent, compare complete normalized path entries rather than substrings, preserve unrelated entries and their order and registry value type, and avoid truncation or lost concurrent changes. Do not introduce a second installer, background cleanup service or periodic PATH rewriting to compensate for an incorrect writer.

For a reported accumulation, identify the actual persistent write paths and distinguish executable resolution, installed executable availability and broken links from PATH configuration. Repair the writer first; any authorized one-time cleanup must preserve valid tools and user-owned entries, back up the original value, verify readback and leave unrelated settings and directories untouched. Do not infer that a missing executable can be repaired by PATH changes alone.

Qualify the existing affected lifecycle with the smallest focused native check: persistent user and machine PATH remain exactly unchanged across temporary install, repair, update, launch and retirement paths, while required child commands still resolve in their execution scope. Exercise repeated authorized permanent registration to confirm one stable entry and unchanged unrelated entries. Use a safe fixture for registry-writing behavior and check the actual native boundary as needed; do not require another full application build, signing or release. Keep executable policy, project-specific directories and installation authority in the consuming project's existing operator and launcher.

## Temporary stage lifecycle

Before execution, bind the authoritative revision, exact local stage, persistent cache and output locations through the existing operator. Preserve foreign/dirty stages and concurrent work. Do not copy secrets or incompatible host dependencies into the stage.

After the attempt, preserve required artifacts, diagnostics and reusable state outside the stage. Remove only the owned stage once its processes have finished and recovery bindings are retained. Verify the resolved target is the exact owned child, never an ancestor, shared cache, source authority or link target. Keep Windows filesystem operations in native PowerShell and do not traverse junctions during cleanup.

Report access/preflight, build, installation, signing, publication and cleanup as separate verified outcomes. A WhatIf run does not qualify a build or release. Leave executable preflight and cleanup mechanics in the project operator; do not create a second builder or release controller in this skill.