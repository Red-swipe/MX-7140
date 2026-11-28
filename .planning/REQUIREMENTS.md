# .planning/REQUIREMENTS.md — MX-714 Requirements Registry

> All v1 requirements for MX-714. Each requirement has a unique ID, category, description, acceptance criteria, and phase mapping.
> Requirements marked **Active** must be implemented. Requirements marked **Out of Scope** must not be implemented.
> New requirements require Claude approval and must be added here before implementation begins.

---

## Categories

| Prefix | Category |
|--------|---------|
| CALC | Calculator Identity — keypad, LCD, functions, modes |
| SUBS | Subscription — pricing, billing, grace period |
| LIC | Licensing / Cerberus — signing, device binding, offline verification |
| PKG | Packaging — installer, distribution |
| SEC | Security — key protection, dependency audit, build |

---

## CALC — Calculator Identity

| ID | Requirement | Acceptance Criteria | Phase | Status |
|----|------------|--------------------|----|--------|
| CALC-001 | Keypad layout preserved | Every physical key on the Casio fx-991EX is present and correctly positioned | 4–5 | Active |
| CALC-002 | LCD rendering preserved | Display appearance matches Casio fx-991EX: dot-matrix LCD style, input line, result line | 4–5 | Active |
| CALC-003 | Button behaviour preserved | Key presses produce correct characters/operations; Shift and Alpha modifiers work correctly | 4–5 | Active |
| CALC-004 | Mathematical functions accurate | All functions match Casio fx-991EX output within display precision | 4 | Active |
| CALC-005 | Mode switching works | COMP, STAT, MATRIX, TABLE modes switch correctly; mode indicator updates | 4–5 | Active |
| CALC-006 | Display symbols correct | All mathematical symbols, function names, and mode indicators render correctly | 4–5 | Active |
| CALC-007 | Angle modes (DEG/RAD/GRA) | Trigonometric results correct in each mode; mode display updates | 4 | Active |
| CALC-008 | Error display | Overflow, underflow, divide-by-zero, domain errors display appropriate error messages | 4 | Active |
| CALC-009 | Memory functions | M+, M-, MR, MC work correctly; memory persists within session | 4 | Active |
| CALC-010 | Regression tests pass | All operations pass regression suite vs. Casio fx-991EX baseline | 4 | Active |

---

## SUBS — Subscription

| ID | Requirement | Acceptance Criteria | Phase | Status |
|----|------------|--------------------|----|--------|
| SUBS-001 | 30-day subscription period | One subscription covers one academy campus for 30 calendar days; multiple devices permitted with no per-device fee | 6 | Active |
| SUBS-002 | 5-day grace period | Application continues to function for 5 calendar days after expiry, with warning | 6 | Active |
| SUBS-003 | PKR 4,000/campus pricing | Licence metadata records academy/campus and PKR 4,000/month subscription scope | 6 | Active |
| SUBS-004 | Manual payment verification | Manual payment verification by Mentis AI precedes licence issuance or renewal | 6 | Active |
| SUBS-005 | Expiry & renewal enforcement | Application locks after grace period; pre-expiry renewal extends expiry by 30 calendar days; post-grace renewal starts a new 30-day term upon reactivation | 6 | Active |

---

## LIC — Licensing / Cerberus

| ID | Requirement | Acceptance Criteria | Phase | Status |
|----|------------|--------------------|----|--------|
| LIC-001 | Ed25519 signature on licence | Every licence file carries a valid Ed25519 signature from Mentis AI's key | 6 | Active |
| LIC-002 | Signature & field verification | Application checks product, academy/campus, device fingerprint, Ed25519 signature, start date, expiry date, and grace rules at launch | 6 | Active |
| LIC-003 | Device-bound activation | Multiple devices permitted per campus subscription (no per-device fee); each activated device receives a device-bound licence; mismatch locks app | 6 | Active |
| LIC-004 | Windows MachineGuid fingerprinting | Device fingerprint derived from `HKLM\SOFTWARE\Microsoft\Cryptography\MachineGuid` | 6 | Active |
| LIC-005 | Offline verification | Licence verification requires no network connection | 6 | Active |
| LIC-006 | Tamper detection | Any modification to licence file detected via signature failure | 6 | Active |
| LIC-007 | Grace period enforcement | 5-day grace period enforced offline; counted from signed expiry date | 6 | Active |
| LIC-008 | Manual device transfer & reactivation | Device transfers, replacements, and reactivations require manual approval and new licence issuance by Mentis AI | 6 | Active |
| LIC-009 | Public key embedded | Ed25519 public key compiled into application; private key never shipped | 6 | Active |
| LIC-010 | Clear error messages | Expired, mismatched, and tampered licences show distinct, user-readable messages | 6 | Active |

---

## PKG — Packaging

| ID | Requirement | Acceptance Criteria | Phase | Status |
|----|------------|--------------------|----|--------|
| PKG-001 | Windows installer | Product distributed as a standard Windows installer (.exe or .msi) | 7 | Active |
| PKG-002 | Clean installation | All files installed correctly; application launches after install | 7 | Active |
| PKG-003 | Clean uninstallation | All files removed; registry cleaned; no orphaned files | 7 | Active |
| PKG-004 | No source code exposed | Installed package contains no readable Python source files or scripts | 7 | Active |
| PKG-005 | No pre-existing dependencies required | Installer bundles all required dependencies | 7 | Active |

---

## SEC — Security

| ID | Requirement | Acceptance Criteria | Phase | Status |
|----|------------|--------------------|----|--------|
| SEC-001 | Private key never distributed | Ed25519 private key not present in repository, installer, or application binary | 2+ | Active |
| SEC-002 | Dependency audit before use | Every dependency audited (see `docs/AUDIT.md`) before inclusion | 2+ | Active |
| SEC-003 | Input validation | Calculator input does not allow code execution; malformed input handled gracefully | 4 | Active |
| SEC-004 | Jules audit of Cerberus code | Independent security audit of all licensing code before Phase 6 merge | 6 | Active |
| SEC-005 | Jules audit of signing code | Independent security audit of Ed25519 verification before Phase 6 merge | 6 | Active |
| SEC-006 | Build security | Installer from official Mentis AI channels only; build reproducibility TBD | 7 | Active |

---

## Out of Scope

| Item | Reason |
|------|--------|
| Cloud sync | Offline-first product |
| Mobile / cross-platform | Windows desktop only |
| Individual user subscriptions | Academies only (DEC-008) |
| Calculator visual redesign | Identity locked (DEC-007) |
| Automatic online payment processing | Manual verification approved |
| Multi-language UI | Not required for target market |

---

## Requirement Traceability

| Phase | Requirements |
|-------|-------------|
| Phase 2 | SEC-001 (ongoing), SEC-002 (audit), LIC-004 (fingerprint research) |
| Phase 3 | Architecture decisions inform all CALC and LIC requirements |
| Phase 4 | CALC-001 through CALC-010, SEC-003 |
| Phase 5 | CALC-001, CALC-002, CALC-003, CALC-005, CALC-006 (desktop integration) |
| Phase 6 | SUBS-001 through SUBS-005, LIC-001 through LIC-010, SEC-004, SEC-005 |
| Phase 7 | PKG-001 through PKG-005, SEC-006 |
