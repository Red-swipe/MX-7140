# Phase 6 — Cerberus and Subscriptions

**Status:** ⏳ Not Started
**Prerequisites:** Phases 4 and 5 complete (application working); Phase 2 Cerberus recovery complete

---

## Goal

Implement the full Cerberus licensing system within the MX-714 application. Device fingerprinting, Ed25519 signature verification, subscription period enforcement, 5-day grace period, and expiry locking. Build any Mentis AI tools needed for licence issuance.

---

## Scope

| Component | Description |
|-----------|------------|
| Device fingerprinting | Read Windows `MachineGuid`; backup fingerprinting if needed |
| Licence loading | Read licence file from known location on device |
| Signature verification | Verify Ed25519 signature using embedded public key; check product, academy/campus, device fingerprint, start date, expiry date, and grace rules |
| Device binding check | Multiple devices permitted per campus (no per-device fee); each device receives a device-bound licence; verify fingerprint matches |
| Expiry & renewal enforcement | Enforce 30-calendar-day period (1 campus per subscription); pre-expiry renewal extends +30 days; post-grace renewal starts new 30-day term; manual payment verification precedes issuance/renewal |
| Grace period | Allow 5-calendar-day grace after expiry with user warning (offline) |
| Lock behaviour | Clear messages for expired, mismatched, tampered licences; manual approval by Mentis AI for transfers, replacements, and reactivation |
| Academy management | Mentis AI tool for issuing licences (private key required) |

---

## Security Requirements (Non-Negotiable)

- Jules must audit all Cerberus implementation code before Phase 6 merges to `main`
- Jules must audit all Ed25519 verification code
- No merge proceeds until Jules signs off — no exceptions
- The Ed25519 private key must never be present in the repository or application

---

## Requirements

SUBS-001 through SUBS-005, LIC-001 through LIC-010, SEC-004, SEC-005

---

## What Belongs Here

- Phase 6 plan files (created by ChatGPT before Phase 6 begins)
- Jules audit report references
- Licence format specification (once determined from Phase 2)

---

## Prerequisites for Starting Phase 6

- [ ] Phase 2 Cerberus recovery complete (`docs/CERBERUS-RECOVERY.md` fully populated)
- [ ] Phase 4 calculator engine complete
- [ ] Phase 5 desktop application complete
- [ ] Architecture for Cerberus integration approved by Claude (Phase 3)
- [ ] ChatGPT has prepared Phase 6 execution prompts
- [ ] Human owner approves Phase 6 start
- [ ] Jules assigned and available for security audit
