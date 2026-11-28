# docs/DECISIONS.md — MX-714 Decision Registry

> This file records all project decisions — approved, proposed, and rejected.
> All agents must read this before making any design or architecture change.
> Do not re-open approved decisions without explicit human and Claude approval.

---

## Decision Format

```
### DEC-NNN: [Short Title]

| Field | Value |
|-------|-------|
| ID | DEC-NNN |
| Date | YYYY-MM-DD |
| Status | Approved / Proposed / Rejected / Superseded |
| Owner | [Who approved or proposed it] |

**Decision:** [What was decided, in one sentence]

**Context:** [Why this decision was needed]

**Rationale:** [Why this option was chosen over alternatives]

**Consequences:** [What this decision affects or constrains]
```

---

## Approved Decisions

---

### DEC-001: Ed25519 Signing for Licence Files

| Field | Value |
|-------|-------|
| ID | DEC-001 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** All MX-714 licence files are signed using Ed25519 digital signatures.

**Context:** Licence files must be verifiable offline without network access. A cryptographic signing scheme is required to prevent tampering.

**Rationale:** Ed25519 provides strong security with compact signatures and fast verification. It is well-supported in modern cryptographic libraries. The asymmetric nature means only Mentis AI (holding the private key) can issue licences, while any installation can verify them using the embedded public key.

**Consequences:** The private key must be held exclusively by Mentis AI and never distributed with the product. The public key is embedded in the application binary. Licence verification is fully offline. Any change to the signing scheme requires re-issuing all licences.

---

### DEC-002: PKR 4,000 Per Campus Per Month Pricing

| Field | Value |
|-------|-------|
| ID | DEC-002 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** MX-714 is priced at PKR 4,000 per academy campus per month. One subscription covers exactly one academy campus.

**Context:** A pricing model was needed for the academy subscription offering.

**Rationale:** Per-campus pricing aligns cost with institutional scale. The PKR amount is set for the target market (Pakistani educational institutions).

**Consequences:** The licensing system must track subscriptions at the campus level (one subscription per campus). Multiple devices are permitted under one campus subscription with no additional per-device subscription charge. Manual payment verification by Mentis AI precedes licence issuance or renewal.

---

### DEC-003: 30-Day Subscription with 5-Day Grace Period

| Field | Value |
|-------|-------|
| ID | DEC-003 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** Subscription period is 30 calendar days. A 5-calendar-day grace period follows expiry before the licence is locked.

**Context:** A subscription period and grace period needed to be defined for the licence enforcement model.

**Rationale:** 30-day periods align with monthly billing. A 5-day grace period accommodates delayed manual payments without immediately disrupting academy operations.

**Consequences:** The Cerberus system must enforce: active → grace → expired state transitions. The licence file must carry a signed start date and expiry date. Offline operation and grace period enforcement must work without network access. Renewal before expiry extends the existing expiry date by another 30 calendar days; renewal after the grace period starts a new 30-day term upon reactivation. Manual payment verification by Mentis AI precedes licence issuance or renewal.

---

### DEC-004: Device-Bound Activation with Manual Reactivation for Transfers

| Field | Value |
|-------|-------|
| ID | DEC-004 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** Multiple devices are permitted under one campus subscription with no additional per-device subscription charge, and each activated device receives a device-bound licence. Device transfers, replacements, and reactivation require manual approval by Mentis AI.

**Context:** Licence sharing and piracy prevention require device binding, while academies may deploy MX-714 across multiple machines within a single subscribed campus. A mechanism for legitimate device transfers and replacements is also needed.

**Rationale:** Device binding prevents licence files from being freely copied across unauthorised machines, while allowing multiple devices per campus without per-device fees supports institutional deployment. Manual reactivation keeps Mentis AI in control of transfer approvals without requiring an online activation server.

**Consequences:** Device fingerprinting (via Windows Registry `MachineGuid`) must be stable and reliable. The Cerberus system must embed the device fingerprint in each signed licence. Transfers, replacements, and reactivations require Mentis AI to manually approve and issue a new licence for the target device.

---

### DEC-005: Cerberus as the Licensing System Name

| Field | Value |
|-------|-------|
| ID | DEC-005 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** The internal licence management system is named Cerberus.

**Context:** A name was needed for the proprietary licensing subsystem.

**Rationale:** Cerberus is the existing name used in prior development; retaining it maintains continuity with existing code and documentation.

**Consequences:** All references to the licensing system use the name Cerberus. Recovery of the original Cerberus implementation is a Phase 2 objective.

---

### DEC-006: Mentis AI Controls the Private Signing Key Exclusively

| Field | Value |
|-------|-------|
| ID | DEC-006 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** The Ed25519 private signing key is generated, stored, and controlled exclusively by Mentis AI. It is never distributed with the product, never stored in the repository, and never accessible to implementation agents.

**Context:** The private key is the root of trust for the entire licensing system. Its compromise would allow anyone to forge licences.

**Rationale:** Keeping the private key exclusively at Mentis AI ensures that licence issuance is fully controlled. No agent, developer, or third party should have access to it.

**Consequences:** Key generation and storage are Mentis AI operational responsibilities. The application binary embeds only the public key. Any key rotation requires re-issuing all active licences.

---

### DEC-007: Preserve Existing Calculator Visual Identity — No Redesign

| Field | Value |
|-------|-------|
| ID | DEC-007 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** The MX-714 must preserve the Casio fx-991EX calculator's keypad layout, LCD appearance, button behaviour, mode switching, and visual experience exactly. No redesign is permitted.

**Context:** The existing `casio_mvp` reference implementation establishes the visual identity. Academies trust the familiar calculator experience.

**Rationale:** Academies adopt MX-714 because it matches the physical device their students use. Any visual or behavioural change undermines the product's value proposition and may confuse students in exams.

**Consequences:** All UI decisions are constrained to preservation, not redesign. Framework selection must support faithful recreation of the existing interface. Any change to visual elements requires explicit human approval.

---

### DEC-008: Academy-Focused Sales Model — Not Individual Users

| Field | Value |
|-------|-------|
| ID | DEC-008 |
| Date | Pre-2026-11-24 |
| Status | **Approved** |
| Owner | Mentis AI |

**Decision:** MX-714 is sold exclusively to educational academies on a per-campus basis. Individual user subscriptions are out of scope.

**Context:** A target market definition was needed to shape the licensing and pricing model.

**Rationale:** Academy-level sales simplify the licensing model (per-campus subscriptions with per-device-bound licences; multiple devices permitted per campus), enable institutional purchasing, and align with the educational tool use case.

**Consequences:** The licensing system does not need individual user accounts. All subscription management is at the campus/institution level. Marketing, support, and pricing are all academy-oriented.

---

## Proposals

> No proposals pending. Architecture and technology stack proposals will be submitted after Phase 2 forensic audit findings are available.

---

## Rejected Decisions

> None yet.

---

## Superseded Decisions

> None yet.
