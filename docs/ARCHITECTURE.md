# docs/ARCHITECTURE.md — MX-714 Architecture

> **Status: UNDECIDED — pending Phase 2 forensic audits**
>
> Do not make framework or structural architecture decisions until Phase 2 audits are complete and Claude has reviewed findings.

---

## Current Status

The MX-714 application architecture is **not yet determined**. No framework has been selected. No structural decisions have been made. This is intentional — architecture choices depend on what is recoverable from the existing `casio_mvp` codebase and reference emulator, which are under forensic audit in Phase 2.

**Decision target:** Phase 3 — Architecture Design

---

## Known Constraints

These constraints are fixed regardless of which framework is selected:

| Constraint | Source | Detail |
|-----------|--------|--------|
| Windows only | Product requirement | Desktop application; no cross-platform requirement |
| Preserve calculator interface | DEC-007 | Keypad layout, LCD appearance, button behaviour must not change |
| Cerberus integration | DEC-005 | Licensing layer must integrate without altering calculator behaviour |
| Offline operation | Commercial requirement | Licence verification must work without network access |
| Device-bound activation | DEC-004 | Fingerprinting via Windows Registry `MachineGuid` |
| Private key not distributed | DEC-006 | Public key embedded in app; private key never shipped |
| No source code exposure | Packaging requirement | Compiled distribution only |

---

## Open Architecture Questions

These questions **must not** be answered until Phase 2 is complete:

### 1. Desktop Framework
Which framework will be used to build the desktop application?

- **Options under consideration:** None selected yet. Framework candidates will emerge from Phase 2 audit of `casio_mvp` and the reference emulator.
- **Decision owner:** Claude (requires forensic findings + explicit approval)
- **Target:** Phase 3

### 2. Rendering Approach
How will the calculator's LCD display and keypad be rendered?

- **Depends on:** Framework selection; audit of existing rendering in `casio_mvp`
- **Constraint:** Must preserve existing visual appearance exactly
- **Target:** Phase 3

### 3. Calculator Engine Integration
How will the mathematical calculation engine be structured and integrated?

- **Depends on:** `casio_mvp` audit findings — what is reusable vs. must be rewritten
- **Constraint:** Must pass regression tests against Casio fx-991EX behaviour
- **Target:** Phase 3–4

### 4. Cerberus Integration Pattern
How will Cerberus licensing integrate with the application lifecycle?

- **Depends on:** Cerberus recovery audit (Phase 2); architecture selection (Phase 3)
- **Constraint:** Must not interfere with calculator behaviour; offline verifiable
- **Target:** Phase 3–6

### 5. Build and Packaging Approach
How will the application be compiled and packaged for distribution?

- **Depends on:** Framework selection
- **Constraint:** No source code exposure; clean Windows installer
- **Target:** Phase 7

---

## What Must NOT Be Decided Yet

The following decisions are explicitly deferred until Phase 3:

- Desktop GUI framework (do not select PyQt, Tkinter, Electron, WPF, or any other)
- Application directory/module structure
- Calculator engine reuse vs. rewrite decision
- Database or state storage approach (if any)
- Build toolchain and compilation strategy

**Rationale:** `casio_mvp` contains an existing implementation. Its architecture, dependencies, and quality must be understood before any decisions are made. Choosing a framework before auditing the existing code risks throwing away viable, proven work.

---

## Decision Log

> Empty — awaiting Phase 3 architecture decisions.

Architecture decisions will be recorded here (and cross-referenced in `docs/DECISIONS.md`) once Phase 2 audit findings are available and Claude has reviewed them.

| ID | Date | Decision | Status |
|----|------|---------|--------|
| — | — | — | Pending Phase 3 |

---

## Related Documents

- `docs/DECISIONS.md` — All project decisions (architecture and commercial)
- `docs/AUDIT.md` — Forensic audit register (Phase 2)
- `.planning/ROADMAP.md` — Phase 3 success criteria for architecture
- `.planning/phases/03-architecture/README.md` — Phase 3 scope
