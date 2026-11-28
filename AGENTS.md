# AGENTS.md — MX-714 Universal Agent Instructions

> **Every agent working on this repository must read this file first.**
> Then read `MEMORY.md` for current project state.

---

## What Is MX-714?

MX-714 is a **premium Windows desktop scientific calculator** built by **Mentis AI**, inspired by the Casio fx-991EX. It is sold to educational academies via monthly subscription licensing.

**Core identity rules (non-negotiable):**
- Preserve the physical keypad layout exactly as it appears on the Casio fx-991EX
- Preserve the LCD display appearance and rendering behaviour
- Preserve button press interactions, visual feedback, and mode switching
- Preserve all mathematical functions and their behaviour
- **Do not redesign or visually alter the calculator** — the existing identity is locked by decision DEC-007

This is not a new calculator design. MX-714 is the existing calculator identity, enhanced with a commercial licensing layer.

---

## Current Project Phase

**Phase 1 — Repository Foundation** (in progress)

No application source code has been written yet. The current work is documentation, planning structure, and agent tooling setup.

See `.planning/STATE.md` for the precise current position within Phase 1.
See `.planning/ROADMAP.md` for all 7 phases and their success criteria.

---

## Mandatory Reading

### Always read before doing any work:

| File | Purpose |
|------|---------|
| `MEMORY.md` | Current project truths — read every session |
| `docs/SECURITY.md` | Security requirements and constraints |
| `docs/WORKFLOW.md` | How work is assigned, handed off, and reviewed |

### Read before any architecture or design change:

| File | Purpose |
|------|---------|
| `docs/ARCHITECTURE.md` | Architecture status and open questions |
| `docs/DECISIONS.md` | All approved and proposed decisions |

---

## Protecting Existing Work

**Before writing or modifying any file:**
1. Check whether the file already exists
2. Read the existing content first
3. Merge or extend — do not overwrite blindly

**Never touch these paths under any circumstances:**
- `.agents/skills/` — installed skill files, do not modify or delete
- `.opencode/` — GSD framework installation, do not modify or delete
- `casio_mvp/` — reference implementation, read-only until Phase 2 audit clears it
- Any reference emulator directory — read-only until Phase 2 audit clears it

---

## Architecture — Follow Approved Decisions Only

The desktop framework and application architecture are **not yet decided**. They depend on forensic audit findings from Phase 2.

**Do not:**
- Select or propose a desktop GUI framework (PyQt, Tkinter, Electron, etc.)
- Write application source code or scaffolding
- Make architecture decisions that belong to Phase 3

**Do:**
- Document questions and constraints in `docs/ARCHITECTURE.md`
- Record proposals in `docs/DECISIONS.md` with status `Proposed`
- Wait for Claude's approval before any architecture decision is finalized

---

## Using Installed Skills

The project has 13 skills installed. Check the manifest before starting any specialised task:

1. Read `.agents/SKILLS-MANIFEST.md` to see what skills are available
2. Find the skill's instruction file at `.agents/skills/<skill-id>/SKILL.md`
3. Read the skill file before using the skill

**Important:** Not all agent environments automatically discover `.agents/skills/`. You must explicitly read skill files when needed — they are not auto-loaded.

GSD workflow commands are in `.opencode/command/`. Check there for structured plan templates, state management commands, and other workflow automation.

---

## Absolute Git Safety Rules

These rules apply to every agent without exception:

| Rule | Detail |
|------|--------|
| **Never** `git reset` | Do not reset HEAD or the working tree |
| **Never** `git clean` | Do not discard untracked files |
| **Never** force push | Do not use `--force` or `--force-with-lease` without explicit human approval |
| **Never** `git add .` | Stage files individually and intentionally |
| **Never** discard untracked files | Untracked files may be work in progress from another agent |
| **Granular commits** | One logical change per commit — never bundle unrelated changes |
| **Conventional commits** | Format: `type(scope): description` — e.g., `docs(agents): add AGENTS.md` |
| **Report before committing** | Always describe what you will commit and ask for confirmation unless operating in a fully autonomous approved plan |

**Conventional commit types:** `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `style`, `ci`

---

## Testing Requirements

Do not write tests for undecided architecture. When tests are appropriate:

| Area | Requirement |
|------|-------------|
| Calculator engine | Mathematical regression tests against known results; must match Casio fx-991EX behaviour |
| UI changes | Must preserve all existing interactions — no regressions |
| Cerberus / licensing | Activation, expiry, grace, tamper detection tests required before any merge |
| Architecture-dependent | Do not write until architecture is decided in Phase 3 |

Mathematical correctness is **non-negotiable**. Any change to calculation logic requires regression test coverage.

---

## Reporting Completion

When a plan or task is complete:

1. Update `.planning/STATE.md` to reflect the new current position
2. Update relevant `docs/` files if the work changed any facts documented there
3. Update `MEMORY.md` if any project truths have changed
4. Report `git status` — list staged, unstaged, and untracked files
5. Do not commit without reporting proposed changes first (unless the plan is marked `autonomous: true` and explicitly approved)

---

## Agent Roles Summary

| Agent | Role |
|-------|------|
| Claude | Chief architect and technical reviewer — approves all architecture decisions |
| ChatGPT | Technical planning, specifications, and execution prompt preparation |
| Codex | Implementation |
| OpenCode | Implementation and repository operations |
| Antigravity | Implementation and visual/UI work |
| GitHub Copilot | Supporting development |
| Jules | Independent code and security audits |

See `docs/AGENT-ROLES.md` for full role descriptions and handoff protocols.

---

## Quick Reference

```
Key files:
  AGENTS.md                    ← this file
  MEMORY.md                    ← current project truths
  docs/ARCHITECTURE.md         ← architecture status (undecided, Phase 2 pending)
  docs/DECISIONS.md            ← all approved and proposed decisions
  docs/SECURITY.md             ← security requirements
  docs/WORKFLOW.md             ← task assignment and handoffs
  .planning/STATE.md           ← current position in roadmap
  .planning/ROADMAP.md         ← all 7 phases
  .agents/SKILLS-MANIFEST.md   ← installed skills inventory
```
