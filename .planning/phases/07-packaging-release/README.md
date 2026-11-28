# Phase 7 — Packaging and Release

**Status:** ⏳ Not Started
**Prerequisites:** All prior phases complete (Phases 1–6)

---

## Goal

Package MX-714 as a professional Windows installer. Compiled application binary, no source code exposure, clean installation and uninstallation, security verification. Prepare for distribution to academies through official Mentis AI channels.

---

## Scope

| Component | Description |
|-----------|------------|
| Compilation | Compile Python application to standalone executable (no source exposure) |
| Installer | Windows installer (.exe or .msi) created with standard toolchain |
| Clean install | All files installed, registry entries correct, app launches |
| Clean uninstall | All files removed, registry cleaned, no orphans |
| Dependency bundling | All required dependencies included; no pre-install required |
| Security verification | Verify public key embedding, no private key present, no source code |
| Build documentation | Build process documented for reproducibility |
| Distribution | Installer published through official Mentis AI channel |

---

## Packaging Constraints

- **No source code** in the installed package — compiled/packaged form only
- **No private key** in the installer or installed files
- Build toolchain TBD pending framework selection (Phase 3)
- Official Mentis AI distribution channel only

---

## Requirements

PKG-001 through PKG-005, SEC-006

---

## Success Criteria

- Application functions correctly from installed path on a clean Windows machine
- All CALC regression tests pass on installed application
- All licensing scenario tests pass on installed application
- Installer passes clean install + clean uninstall test cycle
- No source code recoverable from installed files
- Build process documented

---

## What Belongs Here

- Phase 7 plan files (created by ChatGPT before Phase 7 begins)
- Installer build scripts and configuration
- Release checklist
- Distribution notes

---

## Prerequisites for Starting Phase 7

- [ ] Phase 6 complete: Cerberus licensing implemented and Jules-audited
- [ ] All CALC regression tests passing in integrated application
- [ ] All licensing scenario tests passing
- [ ] ChatGPT has prepared Phase 7 execution prompts
- [ ] Human owner approves Phase 7 start
- [ ] Packaging/build toolchain decided (Phase 3 architecture)
