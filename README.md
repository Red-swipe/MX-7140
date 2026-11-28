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
4. **Academy-scale reliability** — Mathematically correct, regression-tested, suitable for classroom teaching and projector demonstrations.

---

## Current Status

**Pre-implementation planning — existing MVP productisation.** The working calculator already exists in [Red-swipe/mvp](https://github.com/Red-swipe/mvp): a shared Python engine with 12 modes, an HTML/CSS/JavaScript frontend using KaTeX and Casio-style fonts, `mvp_server.py`, hundreds of tests (historical baseline: 643 passing), and classroom-used v0.12.

The gap is desktop delivery. The first milestone is a standalone `MX-714.exe` with its own window and installer, hosting the existing frontend in a WebView2 shell. The licence-ID step is initially a non-enforcing placeholder. Engine regression hardening and a Jules algorithm audit follow; real Cerberus is deferred.

| Phase | Name | Status |
|---|---|---|
| 0 | Short review of existing MVP | Pending |
| 1 | Windows desktop shell and installer | Pending |
| 2 | Engine regression and algorithm audit | Pending |
| 3 | Cerberus licensing | Deferred |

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
| [`.planning/ROADMAP.md`](.planning/ROADMAP.md) | Desktop-first roadmap and day-by-day sprint |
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
├── .planning/                  # Productisation planning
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

> **The working application source is maintained separately in [Red-swipe/mvp](https://github.com/Red-swipe/mvp). This repository is the planning companion.

---

## Development Entrypoint

**For any agent starting work on this repository:**

1. Read `AGENTS.md` — operating rules, Git safety, skill usage
2. Read `MEMORY.md` — current truths and constraints
3. Check `.planning/STATE.md` — where we are right now
4. Read the relevant phase plan in `.planning/phases/<phase>/`

---

## Planned Development Process

1. **Short MVP review:** pin the existing source commit, inspect server/frontend/dependencies and run the current tests.
2. **Desktop application:** prove a WebView2 shell around the unchanged frontend; hide and manage the local Python server; ship `MX-714.exe` and a proper installer. Add a licence-ID placeholder that accepts anything.
3. **Engine hardening:** build approximately 10,000 meaningful regression cases across all 12 modes, reproduce and fix known calculus defects, then have Jules audit the algorithms.
4. **Cerberus:** implement real licensing only after desktop delivery and engine hardening.

---

## Technology Stack

> **Desktop shell evaluation pending.** The existing HTML/CSS/JavaScript frontend is the UI baseline. Evaluate a native Windows WebView2 shell first; do not rebuild the LCD or engine.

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
