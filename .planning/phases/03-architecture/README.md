# Phase 3 — Architecture Design

**Status:** ⏳ Not Started
**Prerequisites:** Phase 2 forensic audit findings complete

---

## Goal

Select the desktop framework, design the calculator engine architecture, design the rendering approach, and plan Cerberus integration. Record all decisions formally. No application code is written in this phase — only decisions and specifications.

---

## Key Questions This Phase Must Answer

| Question | Context |
|---------|---------|
| Which desktop GUI framework? | Depends on `casio_mvp` audit — reuse existing or choose new |
| Reuse or rewrite `casio_mvp`? | Depends on audit quality and licence findings |
| How is the LCD rendered? | Canvas drawing, widget-based, or other — must match Casio exactly |
| How does Cerberus integrate? | At launch? Periodic checks? API boundary? |
| What is the build/packaging approach? | Depends on framework |

---

## Deliverables

- Framework selection decision (recorded in `docs/DECISIONS.md`)
- Calculator engine architecture specification
- Rendering approach design
- Cerberus integration pattern
- Phase 4 and 5 execution prompts prepared by ChatGPT

---

## What Belongs Here

- Architecture decision records (interim documents before they move to `docs/DECISIONS.md`)
- Architecture diagrams and design documents
- Phase 4/5 plan file drafts

---

## Prerequisites for Starting Phase 3

- [ ] Phase 2 all audits complete and findings recorded in `docs/AUDIT.md`
- [ ] `docs/CERBERUS-RECOVERY.md` fully populated
- [ ] Human owner approves Phase 3 start
- [ ] Claude available for architecture review and approval
