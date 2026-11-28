# .planning/ROADMAP.md — MX-714 Development Roadmap

> Seven phases from repository foundation to packaged release.
> Each phase has a goal, dependencies, requirements, success criteria, and plans.
> No phase begins until its prerequisites are met and Claude has approved the transition.

---

## Phase Overview

```
Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5 → Phase 6 → Phase 7
  Repo      Audits    Arch     Engine    Desktop   Cerberus  Package
  Found.    [P2]      [P3]     [P4]      [P5]      [P6]      [P7]
  [CURRENT]
```

---

### Phase 1: Repository Foundation

**Status:** 🔄 IN PROGRESS (awaiting Phase 1 commit approval)

**Goal**: Establish the engineering foundation: documentation, agent tooling, planning structure, and Git workflow. Enable all subsequent development to proceed in an organised, multi-agent environment.

**Depends on**: Nothing (first phase)

**Requirements**: None (foundation work, not feature implementation)

**Success Criteria** (what must be TRUE):
1. `AGENTS.md` exists with complete agent operating instructions
2. `MEMORY.md` exists with current project truths
3. `README.md` exists with product overview and documentation index
4. All `docs/` files exist with meaningful content
5. `.planning/` directory structure complete with all 7 phase directories
6. `.planning/PROJECT.md`, `ROADMAP.md`, `REQUIREMENTS.md`, `STATE.md` all complete
7. 13 skills installed in `.agents/skills/` (complete)
8. GSD v1.42.3 installed in `.opencode/` (complete)
9. All Phase 1 plan files committed
10. `git status` shows a clean, committed state

**Plans:**

| Plan | Description | Status |
|------|------------|--------|
| 01-01 | Repository structure and Git setup | ✅ Complete |
| 01-02 | Skills installation and manifest | ✅ Complete |
| 01-03 | Documentation foundation | ✅ Complete |
| 01-04 | GSD planning setup | ✅ Complete |

---

### Phase 2: Forensic Codebase Audits

**Status:** ⏳ NOT STARTED

**Goal**: Fully understand the existing codebase before writing a single line of new application code. Audit `casio_mvp`, the reference emulator, and Cerberus. Identify all assets, dependencies, and IP considerations. Produce findings that enable Phase 3 architecture decisions.

**Depends on**: Phase 1 complete

**Requirements**: SEC-001, SEC-002, LIC-004 (research), AUDIT-001 through AUDIT-007

**Success Criteria** (what must be TRUE):
1. `casio_mvp` codebase fully audited (language, structure, engine, dependencies, quality)
2. Reference emulator audited (accuracy, licence, usability as baseline)
3. Cerberus recovery complete — `docs/CERBERUS-RECOVERY.md` fully populated
4. All fonts and assets catalogued with licence status
5. Dependency audit complete — all existing dependencies assessed
6. IP/copyright review complete
7. Jules security audit of existing code complete
8. `docs/AUDIT.md` fully populated with findings
9. `MEMORY.md` updated with audit findings
10. Architecture inputs ready for Phase 3

**Plans:** TBD — to be prepared by ChatGPT after Phase 1 completes

---

### Phase 3: Architecture Design

**Status:** ⏳ NOT STARTED

**Goal**: Select the desktop framework, design the calculator engine architecture, design the rendering approach, and plan the Cerberus integration pattern. Record all decisions. No code is written in this phase — only decisions and specifications.

**Depends on**: Phase 2 forensic audit findings

**Requirements**: All CALC and LIC requirements inform architecture; no requirement is implemented in this phase

**Success Criteria** (what must be TRUE):
1. Desktop GUI framework selected and approved by Claude
2. Framework selection recorded in `docs/DECISIONS.md`
3. Calculator engine architecture designed (new vs. reuse from `casio_mvp` decided)
4. Rendering approach decided (how LCD and keypad will be drawn)
5. Cerberus integration pattern decided (how licensing integrates with application lifecycle)
6. Build and packaging approach decided
7. All decisions recorded in `docs/DECISIONS.md` and `docs/ARCHITECTURE.md`
8. ChatGPT has prepared Phase 4 and Phase 5 execution prompts

**Plans:** TBD — to be prepared by ChatGPT after Phase 2 completes

---

### Phase 4: Core Calculator Development

**Status:** ⏳ NOT STARTED

**Goal**: Implement the mathematical calculation engine: expression parsing, all Casio fx-991EX functions, memory, angle modes, and error handling. Mathematical correctness is non-negotiable. No UI in this phase — engine only.

**Depends on**: Phase 3 architecture decisions

**Requirements**: CALC-001 through CALC-010, SEC-003

**Success Criteria** (what must be TRUE):
1. Expression parser correctly parses all Casio fx-991EX syntax
2. All arithmetic operations produce correct results
3. All trigonometric functions correct in DEG, RAD, GRA modes
4. All scientific functions (log, ln, powers, roots, hyperbolic) correct
5. Statistics mode functions correct
6. Matrix operations correct
7. Error cases handled correctly (overflow, underflow, domain errors, divide by zero)
8. Memory functions (M+, M-, MR, MC) work correctly
9. Full regression test suite passes against Casio fx-991EX baseline
10. Jules security audit of expression parser complete (no injection risk)

**Plans:** TBD — to be prepared by ChatGPT after Phase 3 completes

---

### Phase 5: Desktop Application

**Status:** ⏳ NOT STARTED

**Goal**: Integrate the calculator engine into a Windows desktop application. Implement the full calculator interface: keypad, LCD rendering, button interactions, mode display, and application lifecycle. The result must be visually and behaviourally identical to the Casio fx-991EX.

**Depends on**: Phase 4 calculator engine complete and tested

**Requirements**: CALC-001, CALC-002, CALC-003, CALC-005, CALC-006 (all in desktop context)

**Success Criteria** (what must be TRUE):
1. Application launches on Windows as a desktop window
2. All keypad buttons rendered and interactive — layout matches Casio fx-991EX
3. LCD display renders input expression and result correctly
4. Shift and Alpha modifiers display and function correctly
5. Mode switching (COMP, STAT, MATRIX, etc.) updates display and available functions
6. Physical keyboard mapping works (optional keyboard input)
7. Application performs correctly with no rendering glitches
8. All CALC regression tests pass in integrated application context

**Plans:** TBD — to be prepared by ChatGPT after Phase 4 completes

---

### Phase 6: Cerberus and Subscriptions

**Status:** ⏳ NOT STARTED

**Goal**: Implement the full Cerberus licensing system within the application. Device fingerprinting, Ed25519 signature verification, subscription period enforcement, grace period, and expiry locking. Academy management tools for Mentis AI.

**Depends on**: Phase 4 and Phase 5 (application working); Phase 2 Cerberus recovery complete

**Requirements**: SUBS-001 through SUBS-005, LIC-001 through LIC-010, SEC-004, SEC-005

**Success Criteria** (what must be TRUE):
1. Application reads and verifies a Cerberus licence file at launch
2. Valid licence allows full application use
3. Expired licence within grace shows warning but allows use
4. Expired licence past grace locks application with clear message
5. Wrong device fingerprint locks application with clear message
6. Tampered licence file detected and application locked
7. 30-day subscription period enforced from signed expiry date
8. 5-day grace period enforced offline
9. Ed25519 public key correctly embedded (private key never present)
10. Jules security audit of all licensing code complete — no critical findings
11. All licensing test scenarios pass (see `docs/TESTING.md`)

**Plans:** TBD — to be prepared by ChatGPT after Phase 5 completes

---

### Phase 7: Packaging and Release

**Status:** ⏳ NOT STARTED

**Goal**: Package MX-714 as a professional Windows installer. Compiled application, no source code exposure, clean install/uninstall, security verification. Prepare for distribution to academies.

**Depends on**: All prior phases complete

**Requirements**: PKG-001 through PKG-005, SEC-006

**Success Criteria** (what must be TRUE):
1. Application compiled — no Python source files in distribution
2. Windows installer (.exe or .msi) produced
3. Installer installs application cleanly on a fresh Windows machine
4. Installer uninstalls completely with no orphaned files or registry entries
5. Installed application passes all CALC regression tests
6. Installed application passes all licensing scenario tests
7. Installer distributed through official Mentis AI channel
8. Build process documented for reproducibility

**Plans:** TBD — to be prepared by ChatGPT after Phase 6 completes
