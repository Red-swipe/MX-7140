# Phase 2 — Forensic Codebase Audits

**Status:** ⏳ Not Started
**Prerequisites:** Phase 1 complete (all documentation and planning in place)

---

## Goal

Fully understand the existing codebase before writing any new application code. Produce findings that enable Phase 3 architecture decisions.

---

## Audit Objectives

| Audit | Target | Key Questions |
|-------|--------|--------------|
| AUDIT-001 | `casio_mvp` | Language? Framework? Engine quality? What is reusable? |
| AUDIT-002 | Reference emulator | Accuracy? Licence? Usable as regression baseline? |
| AUDIT-003 | Cerberus | What survives? Licence format? Ed25519 implementation? Gaps? |
| AUDIT-004 | Fonts and assets | Origin? Licence? Commercial distribution rights? |
| AUDIT-005 | Dependencies | What exists? CVEs? Licence compatibility? |
| AUDIT-006 | IP / copyright | Trademark concerns? Code IP? Asset rights? |
| AUDIT-007 | Security (initial) | Security concerns in existing code? |

---

## What Belongs Here

This directory holds:
- Audit plan files (to be created by ChatGPT at Phase 2 start)
- Audit execution notes
- Findings summaries per audit

Detailed findings are recorded in:
- `docs/AUDIT.md` — audit register with all findings
- `docs/CERBERUS-RECOVERY.md` — full Cerberus recovery report
- `.planning/research/` — raw research artifacts

---

## Phase 2 Plans

Plans for Phase 2 will be prepared by ChatGPT after Phase 1 completes.

---

## Prerequisites for Starting Phase 2

- [ ] Phase 1 complete and committed to `main`
- [ ] Human owner approves Phase 2 start
- [ ] ChatGPT has prepared Phase 2 execution prompts
- [ ] Phase 2 agent assigned
