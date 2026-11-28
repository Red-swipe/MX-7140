# .planning/research/ — Research Artifacts

This directory holds research artifacts gathered during Phase 2 forensic audits and beyond.

**Current status:** Empty — Phase 2 has not started.

---

## Purpose

When Phase 2 agents conduct forensic audits, they store their raw research here:
- Notes and findings from code reading
- Reference captures from `casio_mvp` or the reference emulator
- Recovered licence file samples (redacted if needed)
- Dependency research notes
- Asset catalogues

Formal audit findings are recorded in `docs/AUDIT.md`. This directory is for working notes and evidence.

---

## Directory Structure (to be created during Phase 2)

```
research/
├── casio-mvp/           # casio_mvp codebase audit notes
├── reference-emulator/  # Reference emulator audit notes
├── cerberus/            # Cerberus recovery artifacts
├── assets/              # Font and asset catalogue
├── dependencies/        # Dependency research
└── ip-review/           # IP and copyright research
```

Subdirectories will be created by Phase 2 agents as needed.

---

## Usage Guidelines

- Use markdown files for notes and findings
- Link to specific files in the codebase rather than copying large amounts of code
- Record the date and agent name at the top of each research document
- When an audit is complete, summarise findings in `docs/AUDIT.md` and update `MEMORY.md`
