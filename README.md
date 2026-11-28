# MX-714

**Premium Windows Desktop Scientific Calculator**
*by Mentis AI — Academy Subscription Edition*

---

## Product Overview

MX-714 is a faithful Windows desktop recreation of the **Casio fx-991EX** scientific calculator, built for educational academies. It preserves the original calculator's physical keypad layout, LCD appearance, button interaction model, and full mathematical function set — while adding a commercial subscription licensing layer for institutional deployment.

Academies subscribe on a per-campus, monthly basis. Licensing is managed by **Cerberus**, Mentis AI's internal licence management system using Ed25519 digital signatures and device-bound activation.

---

## Project Objectives

1. **Preserve calculator identity** — The MX-714 must look, feel, and behave exactly like the Casio fx-991EX on a Windows desktop. No visual redesign.
2. **Add subscription licensing** — Cerberus licensing: device-bound, Ed25519-signed licences, offline verifiable, with grace period enforcement.
3. **Clean Windows packaging** — Distribute as a professional installer; no source code exposed.
4. **Academy-scale reliability** — Mathematically correct, regression-tested, stable for exam use.

---

## Current Status

**Phase 1 — Engineering Foundation** (in progress)

No application source code has been written yet. The current work establishes the documentation foundation, agent tooling, and planning structure that all subsequent development phases depend on.

| Phase | Name | Status |
|-------|------|--------|
| 1 | Repository Foundation | 🔄 In Progress |
| 2 | Forensic Codebase Audits | ⏳ Not Started |
| 3 | Architecture Design | ⏳ Not Started |
| 4 | Core Calculator Development | ⏳ Not Started |
| 5 | Desktop Application | ⏳ Not Started |
| 6 | Cerberus and Subscriptions | ⏳ Not Started |
| 7 | Packaging and Release | ⏳ Not Started |

---

## Documentation Index

### Core Documents
| File | Purpose |
|------|---------|
| [`AGENTS.md`](AGENTS.md) | Universal agent operating instructions — read first |
| [`MEMORY.md`](MEMORY.md) | Current project truths |

### Technical Documentation (`docs/`)
| File | Purpose |
|------|---------|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Architecture status and open questions |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | Decision registry (approved and proposed) |
| [`docs/SECURITY.md`](docs/SECURITY.md) | Security requirements and constraints |
| [`docs/WORKFLOW.md`](docs/WORKFLOW.md) | Task assignment, handoffs, and Git workflow |
| [`docs/AGENT-ROLES.md`](docs/AGENT-ROLES.md) | Multi-agent operating model |
| [`docs/TESTING.md`](docs/TESTING.md) | Testing strategy |
| [`docs/AUDIT.md`](docs/AUDIT.md) | Forensic audit register |
| [`docs/CERBERUS-RECOVERY.md`](docs/CERBERUS-RECOVERY.md) | Cerberus recovery audit template |
| [`docs/CHANGELOG.md`](docs/CHANGELOG.md) | Project changelog |

### Planning (`.planning/`)
| File | Purpose |
|------|---------|
| [`.planning/PROJECT.md`](.planning/PROJECT.md) | Product context, goals, key decisions |
| [`.planning/ROADMAP.md`](.planning/ROADMAP.md) | All 7 phases with success criteria |
| [`.planning/REQUIREMENTS.md`](.planning/REQUIREMENTS.md) | All v1 requirements with IDs |
| [`.planning/STATE.md`](.planning/STATE.md) | Current position in roadmap |
| [`.planning/MILESTONES.md`](.planning/MILESTONES.md) | Milestone log |

---

## Repository Structure

```
MX-714/
├── AGENTS.md                   # Universal agent instructions
├── MEMORY.md                   # Current project truths
├── README.md                   # This file
│
├── docs/                       # Technical documentation
│   ├── ARCHITECTURE.md         # Architecture (undecided, Phase 2 pending)
│   ├── DECISIONS.md            # Decision registry
│   ├── SECURITY.md             # Security requirements
│   ├── WORKFLOW.md             # Workflow and handoffs
│   ├── AGENT-ROLES.md          # Multi-agent model
│   ├── TESTING.md              # Testing strategy
│   ├── AUDIT.md                # Forensic audit register
│   ├── CERBERUS-RECOVERY.md    # Cerberus recovery template
│   └── CHANGELOG.md            # Changelog
│
├── .planning/                  # GSD planning structure
│   ├── PROJECT.md              # Product context
│   ├── ROADMAP.md              # Phase roadmap
│   ├── REQUIREMENTS.md         # Requirements registry
│   ├── STATE.md                # Current state
│   ├── MILESTONES.md           # Milestone log
│   ├── research/               # Phase 2 research artifacts
│   └── phases/
│       ├── 01-repository-foundation/
│       ├── 02-forensic-audits/
│       ├── 03-architecture/
│       ├── 04-core-calculator/
│       ├── 05-desktop-application/
│       ├── 06-cerberus-subscriptions/
│       └── 07-packaging-release/
│
├── .agents/                    # Agent tooling
│   ├── SKILLS-MANIFEST.md      # Installed skills inventory
│   └── skills/                 # 13 installed skill packs
│
├── .opencode/                  # GSD v1.42.3 framework
│   └── command/                # Workflow commands
│
└── .github/                    # GitHub configuration
```

> **Application source code** (`src/`, `casio_mvp/`, etc.) will appear in Phases 3–7 after forensic audits and architecture decisions are complete.

---

## Development Entrypoint

**For any agent starting work on this repository:**

1. Read `AGENTS.md` — operating rules, Git safety, skill usage
2. Read `MEMORY.md` — current truths and constraints
3. Check `.planning/STATE.md` — where we are right now
4. Read the relevant phase plan in `.planning/phases/<phase>/`

---

## Planned Development Process

| Phase | Goal |
|-------|------|
| **1 — Repository Foundation** | Engineering documentation, agent tooling, planning structure |
| **2 — Forensic Audits** | Audit `casio_mvp`, reference emulator, recover Cerberus, review assets and licences |
| **3 — Architecture Design** | Select framework, design engine and rendering, plan Cerberus integration |
| **4 — Core Calculator** | Implement calculation engine, expression parser, functions, modes, regression tests |
| **5 — Desktop Application** | Desktop UI, keypad interactions, LCD rendering, application lifecycle |
| **6 — Cerberus and Subscriptions** | Academy management, licensing, activation, signatures, grace period |
| **7 — Packaging and Release** | Windows installer, distribution, security verification |

---

## Technology Stack

> **Undecided.** The desktop framework and application architecture will be selected in Phase 3, after forensic audits in Phase 2 determine what is recoverable from `casio_mvp` and the reference emulator.

**What is decided:**
- Platform: Windows desktop only
- Licence signing: Ed25519
- Licensing system: Cerberus (Mentis AI proprietary)
- Device fingerprinting: Windows Registry `MachineGuid`

---

## Commercial Details

| Field | Value |
|-------|-------|
| Customer type | Educational academies (1 campus per subscription) |
| Price | PKR 4,000 per campus per month (no additional per-device fee) |
| Subscription period | 30 calendar days |
| Grace period | 5 calendar days |
| Renewal rules | Pre-expiry renewal extends expiry by 30 calendar days; post-grace starts new 30-day term upon reactivation |
| Payment verification | Manual (precedes licence issuance or renewal) |
| Offline usage | Supported while signed licence is valid, including grace period |
| Device binding | Multiple devices permitted per campus; each device receives a device-bound licence; transfers/replacements/reactivation require manual Mentis AI approval |

---

*MX-714 — Mentis AI*
