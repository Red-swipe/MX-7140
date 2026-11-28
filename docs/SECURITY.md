# docs/SECURITY.md — MX-714 Security Requirements

> This document defines security requirements, constraints, and practices for MX-714.
> All agents must read this before implementing any feature with security implications.
> Security-critical code requires Jules review before merging.

---

## Application Security

### Input Validation
- All calculator expression input must be sanitised before evaluation
- The expression parser must not execute arbitrary code — no `eval()` or equivalent with unsanitised input
- Numeric overflow, underflow, and undefined operations (e.g., division by zero) must be handled gracefully with correct error display — not unhandled exceptions
- Input length must be bounded to prevent memory or display issues
- Mode-specific input constraints must be enforced (e.g., valid angle ranges per mode)

### No Code Injection
- The calculator input field must be treated as a mathematical expression — not as a code execution interface
- If a sandboxed evaluation engine is used, the sandbox must be verified to prevent escape
- Dependencies that perform expression evaluation must be audited before use (see Dependency Security)

---

## Dependency Security

- All third-party libraries must be audited before inclusion in the project
- Each dependency must be recorded in `docs/AUDIT.md` under the Dependency Audit section
- Minimum requirements for any dependency:
  - Actively maintained (not abandoned or archived)
  - Known CVEs reviewed and assessed
  - Licence compatible with commercial distribution
- Dependency versions must be pinned in the requirements/lock file
- No dependency should be added without prior audit and human approval

---

## Device Fingerprinting

### Primary Method
- Device fingerprint is derived from the Windows Registry value:
  `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Cryptography\MachineGuid`
- The `MachineGuid` value is used as the primary stable device identifier

### Backup Fingerprinting
- If the primary `MachineGuid` is unavailable or has been tampered with, a backup fingerprinting strategy must be employed
- Backup strategy: TBD during Phase 3 architecture design (candidates include hardware serial numbers, volume identifiers)
- The fingerprinting strategy must be documented in `docs/ARCHITECTURE.md` once decided

### Fingerprint Protection
- The device fingerprint is embedded in the signed licence file by Mentis AI at the time of activation
- The application verifies the licence fingerprint matches the current device fingerprint at launch
- Fingerprint mismatch must result in a clear, non-technical error message and graceful shutdown

---

## Licensing Security

### Ed25519 Signature Verification
- Every licence file must carry an Ed25519 signature produced by Mentis AI's private key
- The application must verify this signature at every launch and periodically during operation
- Licence verification must check: product, academy/campus, device fingerprint, Ed25519 signature, start date, expiry date, and grace period rules
- Signature verification must use a hardened, audited cryptographic library
- Signature verification failure must immediately lock the application

### Licence File Format
- Licence file format is TBD pending Cerberus recovery audit (Phase 2)
- Once determined, the format must be documented and treated as a security-sensitive specification
- The signed payload must include at minimum: product, academy/campus identifier, device fingerprint, start date, expiry date, and subscription period

### Offline Verification
- Licence verification must work without any network connection
- No licence check may require an external call — all verification is done locally using the embedded public key
- The application must function fully offline as long as the licence has not expired

### Tamper Detection
- Modification of the licence file must be detected via signature verification failure
- Modification of the application binary to bypass licence checks is a known threat; build-time mitigations are TBD pending framework selection (Phase 3)

---

## Cryptographic Key Protection

### Private Key
- The Ed25519 private key is generated and held exclusively by Mentis AI
- The private key must **never** be:
  - Stored in this repository (even in encrypted form)
  - Distributed with the application installer
  - Provided to any implementation agent
  - Logged or transmitted
- Key management (generation, storage, backup, rotation) is a Mentis AI operational responsibility

### Public Key
- The Ed25519 public key is embedded in the compiled application binary
- The embedded public key must be verified to match Mentis AI's key pair before each release build
- Public key rotation requires a new application release

### Key Rotation
- If the private key is compromised, all active licences become untrustworthy
- Key rotation procedure: TBD (requires new key pair, new application build, re-issuance of all licences)

---

## Offline Operation

- Offline operation is permitted while the signed licence remains valid, including the 5-calendar-day grace period, regardless of network status
- During the 5-calendar-day grace period after expiry, the application continues to function with a warning
- After the grace period, the application locks regardless of network status
- Renewal before expiry extends the existing expiry date by another 30 calendar days; renewal after the grace period starts a new 30-day term upon reactivation (manual payment verification precedes issuance or renewal)
- The local system clock is the reference for expiry checking (clock tampering resistance: TBD Phase 3)

---

## Build and Distribution Security

### Official Channels Only
- MX-714 installers must be distributed exclusively through official Mentis AI channels
- Users must be warned not to install from unofficial sources

### Build Reproducibility
- Build reproducibility requirements are TBD pending framework selection (Phase 3)
- Goal: identical source + toolchain = identical binary (to allow verification)

### No Source Code Exposure
- The distributed installer must not include Python source files, scripts, or any recoverable source
- Compiled or packaged form only

---

## Security Audit Requirements

### Jules Audit Scope
Jules performs independent security audits of:
- Cerberus licensing implementation (mandatory before Phase 6 merge)
- Ed25519 signing and verification code (mandatory before Phase 6 merge)
- Device fingerprinting implementation (mandatory before Phase 6 merge)
- Expression parser / evaluation engine (mandatory before Phase 4 merge)
- Any dependency identified as security-critical

### Audit Trigger
Any of the following changes require a Jules audit before merging:
- Changes to `cerberus/` module or any licensing code
- Changes to cryptographic verification logic
- Changes to device fingerprinting
- New third-party dependency added with security surface area
- Changes to expression parsing or evaluation

### Audit Records
All audit findings are recorded in `docs/AUDIT.md`.
