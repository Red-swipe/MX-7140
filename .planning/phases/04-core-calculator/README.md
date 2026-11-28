# Phase 4 — Core Calculator Development

**Status:** ⏳ Not Started
**Prerequisites:** Phase 3 architecture decisions complete and approved by Claude

---

## Goal

Implement the mathematical calculation engine: expression parsing, all Casio fx-991EX mathematical functions, memory, angle modes, and error handling. Mathematical correctness is non-negotiable. This phase produces the engine — no desktop UI.

---

## Scope

| Component | Description |
|-----------|------------|
| Expression parser | Parses Casio fx-991EX syntax including natural display input |
| Arithmetic engine | All basic arithmetic with correct precedence |
| Scientific functions | Trig, log, exponential, hyperbolic, powers, roots |
| Statistics engine | Mean, standard deviation, regression |
| Matrix engine | Entry, arithmetic, determinant, inverse |
| Memory | M+, M-, MR, MC with correct session persistence |
| Angle modes | DEG, RAD, GRA — all trig functions correct in each |
| Error handling | Overflow, underflow, division by zero, domain errors |

---

## Requirements

CALC-001 through CALC-010, SEC-003

---

## Success Criteria

- Full regression test suite passes against Casio fx-991EX baseline
- All edge cases handled correctly
- Jules security audit of expression parser complete — no critical findings
- Claude has reviewed and approved the implementation

---

## What Belongs Here

- Phase 4 plan files (created by ChatGPT before Phase 4 begins)
- Regression baseline fixtures
- Calculator engine audit notes

---

## Prerequisites for Starting Phase 4

- [ ] Phase 3 complete: framework selected, engine architecture decided
- [ ] ChatGPT has prepared Phase 4 execution prompts
- [ ] Human owner approves Phase 4 start
- [ ] Regression baseline captured from `casio_mvp` or reference emulator (Phase 2)
