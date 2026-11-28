# .planning/STATE.md — MX-7140 Current State

> Update at the end of each implementation session.
> Last updated: 2026-11-28

## Position

| Field | Value |
|---|---|
| Project stage | Pre-implementation planning |
| Current phase | Phase 0 — short review of existing MVP |
| Implementation status | Not started in MX-7140 planning project |
| Working calculator | Existing MVP v0.12 in Red-swipe/mvp |
| Desktop application | Not yet delivered |
| Engine | Exists; 12 modes implemented |
| Regression target | Approximately 10,000 meaningful cases |
| Cerberus | Deferred; placeholder only in initial desktop release |

## What already exists

The working MVP is in https://github.com/Red-swipe/mvp, not in this planning repository.

- Shared Python engine with 12 modes: Calculate, Complex, Base-N, Matrix, Vector, Statistics, Distribution, Spreadsheet, Table, Equation, Inequality and Ratio.
- HTML/CSS/JavaScript frontend with KaTeX and Casio-style fonts/LCD presentation.
- Python server: `mvp_server.py`.
- Hundreds of existing tests; historical notes report 643 passing tests.
- v0.12 has been used in a real classroom.

Current gap: the MVP opens through a browser/launcher rather than as a standalone Windows desktop app.

## Current blockers / known defects

| Item | Status | Next action |
|---|---|---|
| Exact MVP commit and current test baseline | To verify | Phase 0 review |
| Desktop shell | Not implemented | Prototype WebView2 host |
| Installer | Not implemented | Package after shell works |
| Licence-ID UI | Not implemented | Add non-enforcing stub; accept any input |
| Numeric differentiation | Known defect: (d(x^2)/dx) at 2 returns ~3.99983 | Reproduce with failing regression test |
| Definite integration | Known defect: integral of `sin(2x)cos²x` from 0 to π/6 returns Math ERROR | Reproduce with failing regression test; exact result 7/32 |
| 10,000-case suite | Target, not yet established | Build category-by-category |
| Jules algorithm audit | Not started | Request after harness and initial categories exist |
| Real Cerberus | Deliberately deferred | Start only after desktop and engine hardening |

## Schedule constraints

- Exams begin 2026-12-07.
- Planning only through 2026-12-21.
- Implementation begins 2026-12-22.
- Day-by-day sprint is documented in `.planning/ROADMAP.md`.

## Next step

On 2026-12-22:
1. Review https://github.com/Red-swipe/mvp and pin the exact v0.12 source commit.
2. Run the existing tests and record the real baseline.
3. Inspect `mvp_server.py`, frontend entry point, asset paths and dependencies.
4. Build a minimal WebView2 proof of concept around the unchanged frontend.
5. Do not begin engine rewrites or Cerberus implementation.

## Operating rules

- Existing MVP is the source of truth; do not rebuild completed modes.
- Preserve the HTML/CSS/JavaScript frontend and LCD fidelity.
- Evaluate a native WebView2 shell before proposing any UI rewrite.
- No browser tab or visible server console in the final desktop app.
- Licence-ID placeholder accepts arbitrary input; no real enforcement yet.
- Tests before fixes for known engine bugs.
- Jules audits algorithms after meaningful tests exist.
- Cerberus is a later phase.
- Planning docs are not a substitute for a working executable.
