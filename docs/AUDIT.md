# docs/AUDIT.md — MX-714 Forensic Audit Register

> This file registers all forensic audits for the MX-714 project.
> All audits are Phase 2 work unless noted otherwise.
> Findings are recorded here as audits are completed.
>
> **Current status: All audits Not Started — Phase 2 has not begun.**

---

## Audit Format

Each audit entry follows this structure:

| Field | Detail |
|-------|--------|
| ID | AUDIT-NNN |
| Phase | When this audit runs |
| Status | Not Started / In Progress / Complete / Blocked |
| Assigned To | Agent responsible for conducting the audit |
| Prerequisites | What must be true before this audit can begin |
| Objective | What the audit must determine |
| Scope | What files, directories, or systems are in scope |
| Expected Deliverables | What output the audit must produce |
| Findings | (Populated after audit completion) |

---

## AUDIT-001: casio_mvp Codebase Audit

| Field | Value |
|-------|-------|
| ID | AUDIT-001 |
| Phase | Phase 2 |
| Status | **Not Started** |
| Assigned To | TBD (Phase 2 agent) |
| Prerequisites | Phase 1 complete |

**Objective:** Understand the existing `casio_mvp` codebase completely — its structure, language, dependencies, calculation engine, rendering approach, and overall quality. Determine what can be reused, what must be replaced, and what must be preserved.

**Scope:**
- All source files in `casio_mvp/`
- All dependencies referenced by `casio_mvp`
- Build system and packaging configuration (if any)

**Expected Deliverables:**
- Language and framework identification
- Module/file structure map
- Dependency list with versions
- Calculator engine assessment (quality, correctness, reusability)
- Rendering approach identification
- Known defects or concerns
- Recommendation: reuse / refactor / rewrite (each module)

**Findings:**
> *Pending — audit not started.*

---

## AUDIT-002: Reference Emulator Audit

| Field | Value |
|-------|-------|
| ID | AUDIT-002 |
| Phase | Phase 2 |
| Status | **Not Started** |
| Assigned To | TBD (Phase 2 agent) |
| Prerequisites | Phase 1 complete |

**Objective:** Understand the reference emulator's structure, capability, and accuracy relative to the physical Casio fx-991EX. Determine whether it can serve as the regression baseline.

**Scope:**
- All source files in the reference emulator directory
- Any test data or reference outputs it provides
- Its licence and usage rights

**Expected Deliverables:**
- Reference emulator description and origin
- Accuracy assessment vs. physical Casio fx-991EX
- Licence compatibility with MX-714 commercial distribution
- Usability as a regression test baseline (yes/no with rationale)
- Known deviations from physical device behaviour

**Findings:**
> *Pending — audit not started.*

---

## AUDIT-003: Cerberus Recovery and Inspection

| Field | Value |
|-------|-------|
| ID | AUDIT-003 |
| Phase | Phase 2 |
| Status | **Not Started** |
| Assigned To | TBD (Phase 2 agent) |
| Prerequisites | Phase 1 complete |

**Objective:** Recover the original Cerberus licensing implementation, understand its design, identify what is reusable, and determine gaps between the original design and the new subscription requirements.

**Scope:**
- Any surviving Cerberus source files
- Any existing licence files or test licences
- Any key material (public key only — private key must not be accessed by agents)

**Expected Deliverables:**
- See `docs/CERBERUS-RECOVERY.md` for the full template
- Summary of surviving components
- Gap analysis vs. new subscription requirements (DEC-002, DEC-003, DEC-004)
- Recommendation: recover / rebuild each component

**Findings:**
> *Pending — audit not started. See `docs/CERBERUS-RECOVERY.md`.*

---

## AUDIT-004: Font and Asset Audit

| Field | Value |
|-------|-------|
| ID | AUDIT-004 |
| Phase | Phase 2 |
| Status | **Not Started** |
| Assigned To | TBD (Phase 2 agent) |
| Prerequisites | AUDIT-001 (casio_mvp audit) |

**Objective:** Identify all fonts, images, icons, and other assets used in `casio_mvp` or the reference emulator. Determine their origin, licence, and commercial distribution rights.

**Scope:**
- All font files (`.ttf`, `.otf`, `.woff`, etc.)
- All image assets (icons, backgrounds, button graphics, LCD graphics)
- Any audio assets
- Any Casio-branded or trademarked visual elements

**Expected Deliverables:**
- Complete asset inventory with file paths
- Origin of each asset (created, sourced, or extracted)
- Licence for each asset
- Commercial distribution status (clear / restricted / uncertain)
- Risk assessment for any restricted or uncertain assets
- Recommended action for restricted assets (replace / license / remove)

**Findings:**
> *Pending — audit not started.*

---

## AUDIT-005: Dependency Audit

| Field | Value |
|-------|-------|
| ID | AUDIT-005 |
| Phase | Phase 2, then ongoing |
| Status | **Not Started** |
| Assigned To | TBD (Phase 2 agent), then each implementation agent |
| Prerequisites | AUDIT-001 (to discover existing dependencies) |

**Objective:** Identify, assess, and approve all third-party dependencies before use. Establish a dependency register. Identify any existing dependencies with security or licence issues.

**Scope:**
- All existing dependencies in `casio_mvp`
- All planned dependencies for MX-714 (as they are proposed)
- Python packages, system dependencies, and any C extensions

**Expected Deliverables:**
- Dependency inventory table (name, version, source, licence, maintenance status)
- CVE scan results for each dependency
- Licence compatibility assessment for commercial distribution
- Flagged risks and recommendations

**Findings:**
> *Pending — audit not started.*

---

## AUDIT-006: Licence and Copyright Review

| Field | Value |
|-------|-------|
| ID | AUDIT-006 |
| Phase | Phase 2 |
| Status | **Not Started** |
| Assigned To | TBD (Phase 2 agent) |
| Prerequisites | AUDIT-001, AUDIT-004 |

**Objective:** Identify any intellectual property, copyright, or trademark concerns related to MX-714's visual identity, functionality, or assets. Determine whether commercial distribution requires any licensing agreements with third parties.

**Scope:**
- Casio fx-991EX visual identity and trademark status
- Assets identified in AUDIT-004
- Code originating from open-source projects
- Any Casio-specific features or branding

**Expected Deliverables:**
- IP risk assessment
- Trademark concerns (if any) for visual identity
- Copyright clearance status for all assets
- Recommended actions for any identified concerns

**Findings:**
> *Pending — audit not started.*

---

## AUDIT-007: Security Audit

| Field | Value |
|-------|-------|
| ID | AUDIT-007 |
| Phase | Phase 2 (initial), then ongoing (Phase 4, 6) |
| Status | **Not Started** |
| Assigned To | Jules |
| Prerequisites | Phase 1 complete (initial audit of existing code); Phase 4 complete (calculator engine); Phase 6 complete (Cerberus implementation) |

**Objective:** Independently audit all security-critical components for vulnerabilities, implementation weaknesses, and deviations from security requirements in `docs/SECURITY.md`.

**Scope (Phase 2 — initial):**
- Existing `casio_mvp` code for any security-relevant patterns
- Cerberus recovered code (AUDIT-003)
- Expression evaluation approach

**Scope (Phase 4 — calculator engine):**
- Expression parser and evaluation engine
- Input validation

**Scope (Phase 6 — licensing):**
- Ed25519 signing and verification implementation
- Device fingerprinting implementation
- Licence file format and validation
- Grace period and expiry enforcement

**Expected Deliverables:**
- Security findings report per audit iteration
- Severity classification for each finding (Critical / High / Medium / Low)
- Recommended fixes
- Sign-off on security-critical components before merge

**Findings:**
> *Pending — audit not started.*
