# .planning/PROJECT.md — MX-714 Project Context

---

## What This Is

MX-714 is a **premium Windows desktop scientific calculator** inspired by the Casio fx-991EX, built for Mentis AI's academy subscription service.

It preserves the original calculator's physical keypad layout, LCD appearance, button behaviours, and mathematical functions — while adding a commercial licensing layer for monthly academy subscriptions.

The product identity is locked. MX-714 must look, feel, and behave exactly like the Casio fx-991EX on a Windows desktop. It is not a redesign — it is the existing identity made commercially distributable with professional licensing.

---

## Core Value

A scientifically accurate desktop calculator that academies can trust and license reliably.

---

## Requirements

### Validated (Shipped and in Use)

*None — no application code has been shipped yet.*

### Active (Must Be Implemented)

| ID | Requirement |
|----|------------|
| CALC-001 | Preserve calculator visual identity: keypad layout, LCD appearance, button symbols |
| CALC-002 | Preserve button interaction behaviour exactly (press, shift, alpha, mode switches) |
| CALC-003 | Accurate mathematical functions matching Casio fx-991EX behaviour |
| LIC-001 | Implement Cerberus licensing with Ed25519 digital signatures |
| LIC-002 | Multiple devices permitted per campus (no per-device fee); each activated device receives a device-bound licence (Windows MachineGuid) |
| LIC-003 | Offline licence verification (no network required); checks product, campus, device fingerprint, signature, start/expiry dates, and grace rules |
| SUBS-001 | 30-calendar-day academy subscription period (1 campus per subscription) |
| SUBS-002 | 5-calendar-day grace period after expiry; pre-expiry renewal extends +30 days, post-grace starts new 30-day term |
| SUBS-003 | Support PKR 4,000/campus/month pricing with manual payment verification before issuance or renewal |
| PKG-001 | Package as a clean Windows installer (no source code exposed) |

### Out of Scope

| Item | Reason |
|------|--------|
| Cloud sync or remote features | Offline-first product |
| Mobile version | Windows desktop only |
| Individual user subscriptions | Academies only (DEC-008) |
| Calculator visual redesign | Existing identity is locked (DEC-007) |
| Automatic online payment | Manual verification is the approved model |
| Cross-platform support | Windows only |

---

## Context

### Existing Codebase
`casio_mvp` exists in this repository as the reference implementation of the calculator. Its architecture, language, and quality are not yet determined — that is the purpose of Phase 2 forensic audits. The reference emulator provides an additional reference point.

### Architecture Status
Completely undecided. No framework has been selected. No structural decisions have been made. This is intentional — architecture choices must follow from Phase 2 audit findings.

### Cerberus Status
The original Cerberus licensing system exists but has not been audited. Its current state (surviving code, format, completeness) is unknown. Phase 2 will determine what is recoverable.

---

## Constraints

| Constraint | Detail |
|-----------|--------|
| Tech stack | Undecided — pending Phase 2 forensic audits |
| Platform | Windows only |
| Calculator identity | Visual identity and behaviour must not change (DEC-007) |
| Private key | Ed25519 private signing key must never be distributed with the product (DEC-006) |
| Cerberus implementation | Do not implement until Phase 2 recovery is complete |
| Reference code | Do not modify `casio_mvp` or reference emulator until Phase 2 audit clears them |

---

## Key Decisions

| ID | Decision | Status |
|----|---------|--------|
| DEC-001 | Ed25519 signing for licence files | Approved |
| DEC-002 | PKR 4,000 per campus per month; 1 campus per subscription | Approved |
| DEC-003 | 30-calendar-day subscription, 5-calendar-day grace period, renewal rules | Approved |
| DEC-004 | Multiple devices per campus (no per-device fee), device-bound licences, manual approval for transfers/replacements/reactivation | Approved |
| DEC-005 | Licensing system named Cerberus | Approved |
| DEC-006 | Mentis AI controls private signing key exclusively | Approved |
| DEC-007 | Preserve existing calculator visual identity — no redesign | Approved |
| DEC-008 | Academy-focused sales model only — not individual users | Approved |

Full decision details in `docs/DECISIONS.md`.

---

## Stakeholders

| Role | Detail |
|------|--------|
| Product owner | Mentis AI |
| Chief architect | Claude |
| Implementation | Codex, OpenCode, Antigravity |
| Security auditor | Jules |
| Technical planning | ChatGPT |
| Supporting | GitHub Copilot |

---

## Repository

| Field | Value |
|-------|-------|
| Local path | `E:\FORGE\MX-714` |
| GitHub | https://github.com/Red-swipe/MX-714 |
| Branch | `main` |
