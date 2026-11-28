# docs/CERBERUS-RECOVERY.md — Cerberus Forensic Audit Report

> **Status: PENDING — Forensic audit has not been performed.**
>
> This document is a structured template for the Phase 2 forensic audit of the Cerberus licensing system.
> The agent performing Phase 2 must fill in every section marked **[PENDING]**.
> Do not populate findings based on assumptions — only record what is concretely verified.

---

## Purpose

Cerberus is MX-714's internal licence management system. It is responsible for:
- Generating signed licence files (by Mentis AI, using the Ed25519 private key)
- Verifying licence validity at application launch and periodically during use
- Enforcing device binding, subscription period, and grace period
- Detecting tampering with licence files

Cerberus must be **recovered and fully understood** before any new licensing code is written. The original implementation used Ed25519 signing and Windows `MachineGuid` device fingerprinting — these are established facts, not findings. Everything else about the original implementation must be determined by this audit.

---

## Background (Established — Not Audit Findings)

The following is known prior to the audit:

| Fact | Detail |
|------|--------|
| Signing algorithm | Ed25519 |
| Device fingerprinting | Windows Registry `MachineGuid` |
| Licensing system name | Cerberus |
| Key custody | Mentis AI holds the private key exclusively |

These facts shape the audit but do not substitute for inspecting the actual implementation.

---

## Recovery Objectives

The Phase 2 agent must achieve the following:

1. **Identify all surviving Cerberus files** — Locate any existing source code, configuration, scripts, or data files related to Cerberus
2. **Recover the licence file format** — Determine the structure of Cerberus licence files (fields, encoding, signature placement)
3. **Recover the key generation procedure** — Understand how the Ed25519 key pair was originally generated
4. **Recover the signing procedure** — Understand how licence files were signed (Mentis AI side)
5. **Recover the verification logic** — Understand how the application verified licences
6. **Recover the fingerprinting implementation** — Understand exactly how `MachineGuid` was read and used
7. **Identify reusable components** — Determine which parts of the original Cerberus can be reused safely
8. **Identify unsafe components** — Determine which parts must not be reused (poor implementation, security flaws, incompatibility)
9. **Gap analysis** — Identify what the original Cerberus lacked vs. the new subscription requirements

---

## Instructions for the Phase 2 Agent

1. Read `docs/SECURITY.md` before starting — understand the security requirements Cerberus must meet
2. Read `docs/DECISIONS.md` (DEC-001 through DEC-006) — understand all approved decisions
3. Search for Cerberus-related files in the repository and any associated storage locations
4. Do not attempt to run or execute any recovered Cerberus code without understanding it first
5. Do not access or look for the private key — it is not in this repository and must not be sought
6. Record every finding with concrete evidence (file path, line numbers, code snippets)
7. Mark every section **[PENDING]** as either **[FOUND]**, **[NOT FOUND]**, or **[PARTIAL]** after investigation
8. Update `docs/AUDIT.md` (AUDIT-003) with the summary of findings
9. Update `MEMORY.md` to reflect the new state after Cerberus recovery

---

## Section 1: Surviving Files

**Status: [PENDING]**

> List every file found that is part of or related to the original Cerberus implementation.

| File Path | Description | Lines | Key Contents |
|-----------|------------|-------|-------------|
| — | — | — | — |

**Agent notes:** *(populate after audit)*

---

## Section 2: Recovered Licence Files

**Status: [PENDING]**

> List any existing licence files found (sample, test, or real). Do not include licence files for active customers.

| File | Type (sample/test/real) | Readable | Notes |
|------|------------------------|---------|-------|
| — | — | — | — |

**Licence file structure (if recovered):**

```
[PENDING — describe the licence file format here: fields, encoding, layout]
```

---

## Section 3: Original Ed25519 Implementation Details

**Status: [PENDING]**

> Describe how Ed25519 was implemented in the original Cerberus.

**Library used:** [PENDING]

**Signing side (Mentis AI tool):**
> [PENDING — describe the signing workflow, if any tool or script was found]

**Verification side (application):**
> [PENDING — describe verification logic: when it runs, what it checks, how failures are handled]

**Public key embedding:**
> [PENDING — how was the public key embedded in the application?]

---

## Section 4: MachineGuid Fingerprinting Details

**Status: [PENDING]**

> Describe the original fingerprinting implementation.

**Registry key path:** `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Cryptography\MachineGuid` (expected)

**Actual implementation found:**
> [PENDING — confirm registry path, describe how the value is read]

**Fallback / backup fingerprinting:**
> [PENDING — was there a backup fingerprinting method?]

**How fingerprint is included in licence:**
> [PENDING — raw value? hashed? salted?]

---

## Section 5: Original Key Generation

**Status: [PENDING]**

> Describe how the Ed25519 key pair was originally generated.

**Key generation tool/script found:** [PENDING]

**Key storage method (at Mentis AI):** [PENDING — do not look for private key; describe the approach if any documentation exists]

**Key format:** [PENDING — PEM? raw bytes? base64?]

---

## Section 6: Original Verification Logic

**Status: [PENDING]**

> Describe the full licence verification logic step by step.

```
[PENDING — reconstruct the verification algorithm from found code]

Expected steps:
1. Load licence file from disk
2. Parse licence fields
3. Verify Ed25519 signature
4. Check device fingerprint matches current machine
5. Check expiry date
6. Enforce grace period
7. Allow or deny application launch
```

**When is verification triggered?**
> [PENDING — at launch only? periodically? on specific events?]

**How are failures handled?**
> [PENDING — error messages, shutdown behaviour, logging]

---

## Section 7: Reusable Components

**Status: [PENDING]**

> List components from the original Cerberus that can be safely reused in MX-714.

| Component | Reusable? | Reason | Modifications Needed |
|-----------|----------|--------|---------------------|
| — | — | — | — |

---

## Section 8: Unsafe Components

**Status: [PENDING]**

> List components that must not be reused — due to security flaws, poor implementation, incompatibility, or unknown origin.

| Component | Issue | Recommended Action |
|-----------|-------|------------------|
| — | — | — |

---

## Section 9: Gaps vs. New Subscription Requirements

**Status: [PENDING]**

> Identify what the original Cerberus did not support that MX-714 now requires.

New requirements from approved decisions:

| Requirement | Source | Original Cerberus Supported? | Gap Description |
|------------|--------|---------------------------|----------------|
| 30-calendar-day subscription period | DEC-003 | [PENDING] | [PENDING] |
| 5-calendar-day grace period | DEC-003 | [PENDING] | [PENDING] |
| PKR 4,000/campus pricing (1 campus per subscription) | DEC-002 | N/A (business logic) | — |
| Multi-device per campus (no per-device fee, device-bound licences) | DEC-004 | [PENDING] | [PENDING] |
| Renewal rules (+30 days pre-expiry; new 30-day term post-grace) | DEC-003 | [PENDING] | [PENDING] |
| Manual payment verification flow (before issuance/renewal) | Commercial req | [PENDING] | [PENDING] |
| Offline operation while licence valid (including grace) | Commercial req | [PENDING] | [PENDING] |

---

## Audit Sign-Off

| Field | Value |
|-------|-------|
| Audit conducted by | [PENDING] |
| Audit date | [PENDING] |
| Reviewed by | Claude |
| Review date | [PENDING] |
| Status | Pending |

> After this audit is complete, update:
> - `docs/AUDIT.md` — AUDIT-003 findings
> - `MEMORY.md` — Cerberus recovery status
> - `.planning/STATE.md` — Phase 2 progress
