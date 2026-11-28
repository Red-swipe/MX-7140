# MEMORY.md — MX-714 Current Project Truths

> This file records what is **currently true** about the project.
> It is NOT a historical log. Keep it accurate and up to date.
> Every agent must read this at the start of every session.
> Every agent must update this when facts change.

---

## Product Identity

| Field | Value |
|-------|-------|
| Product name | MX-714 |
| Type | Premium Windows desktop scientific calculator |
| Inspiration | Casio fx-991EX |
| Builder | Mentis AI |
| Target market | Educational academies |
| Sales model | Monthly subscription per campus |

**Identity lock:** The calculator's keypad layout, LCD appearance, button behaviour, calculator interactions, and overall visual experience must be preserved exactly. This is not a redesign — it is the existing identity plus a licensing layer.

---

## Project Status

**Phase 1 — Repository Foundation** — Deliverables Complete (awaiting initial commit)

No application source code has been written yet. The repository has:
- Engineering documentation foundation (complete, verified 2026-11-25)
- 13 skills installed in `.agents/skills/`
- GSD v1.42.3 framework in `.opencode/`
- Phase planning structure (complete, verified 2026-11-25)

See `.planning/STATE.md` for the precise current position.

---

## Repository

| Field | Value |
|-------|-------|
| Local path | `E:\FORGE\MX-714` |
| GitHub | https://github.com/Red-swipe/MX-714 |
| Branch | `main` |
| Commits | None yet |

---

## Approved Decisions

All of the following are finalized. Do not re-propose or debate them.

| ID | Decision |
|----|---------|
| DEC-001 | Ed25519 signing for all licence files |
| DEC-002 | PKR 4,000 per academy campus per month; one subscription covers one campus; manual payment verification |
| DEC-003 | 30-calendar-day subscription with 5-calendar-day grace period; pre-expiry renewal extends +30 days, post-grace starts new 30-day term |
| DEC-004 | Multiple devices permitted per campus (no per-device fee); each device receives a device-bound licence; manual approval for transfers/replacements/reactivation |
| DEC-005 | Licensing system is named Cerberus |
| DEC-006 | Mentis AI controls the private signing key exclusively |
| DEC-007 | Preserve existing calculator visual identity — no redesign |
| DEC-008 | Academy-focused sales model only (per-campus subscriptions) — not individual users |

Full decision records with rationale are in `docs/DECISIONS.md`.

---

## Active Constraints

| Constraint | Detail |
|-----------|--------|
| Framework undecided | No desktop GUI framework has been selected; depends on Phase 2 forensic audits |
| `casio_mvp/` is read-only | Do not modify until Phase 2 audit is complete |
| Reference emulator is read-only | Do not modify until Phase 2 audit is complete |
| Cerberus not implemented | Do not implement licensing code until Phase 2 recovery is complete |
| Private key never distributed | The Ed25519 private key must never be shipped with the product or stored in the repository |

---

## Current Development Phase

**Phase 1 of 7 — Repository Foundation**

What is happening in Phase 1:
- Plan 01-01: Repository structure and Git setup — **Complete**
- Plan 01-02: Skills installation — **Complete**
- Plan 01-03: Documentation foundation — **Complete**
- Plan 01-04: GSD planning setup — **Complete**

---

## Known Unresolved Issues

| Issue | Blocking | Resolution Path |
|-------|---------|----------------|
| Framework not selected | Phase 3 Architecture | Phase 2 forensic audits → Phase 3 decision |
| Application architecture undecided | Phase 3+ | Depends on framework selection |
| Cerberus recovery status unknown | Phase 6 Licensing | Phase 2 forensic audit of Cerberus |
| `casio_mvp` audit not started | Phase 4 Calculator | Phase 2 audit |
| Reference emulator audit not started | Phase 4+ | Phase 2 audit |

---

## Key File Locations

```
AGENTS.md                    — Universal agent instructions
MEMORY.md                    — This file
docs/ARCHITECTURE.md         — Architecture status (undecided)
docs/DECISIONS.md            — Decision registry
docs/SECURITY.md             — Security requirements
docs/WORKFLOW.md             — Workflow and handoff protocols
docs/AGENT-ROLES.md          — Multi-agent operating model
docs/AUDIT.md                — Forensic audit register
docs/CERBERUS-RECOVERY.md    — Cerberus recovery template
docs/TESTING.md              — Testing strategy
docs/CHANGELOG.md            — Changelog
.planning/STATE.md           — Current phase/plan position
.planning/ROADMAP.md         — All 7 phases
.planning/PROJECT.md         — Product context and decisions
.planning/REQUIREMENTS.md    — All v1 requirements
.agents/SKILLS-MANIFEST.md   — Installed skills inventory
```
