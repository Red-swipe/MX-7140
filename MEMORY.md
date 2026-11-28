# MEMORY.md — MX-7140 Current Project Truths

> Current facts only. Update when project reality changes. Read this before every implementation session.

## Product identity

| Field | Value |
|---|---|
| Product | MX-7140 (desktop product name; executable: `MX-714.exe`) |
| Builder | Mentis AI |
| Platform | Windows desktop |
| Product type | Scientific calculator for teaching/classroom projection |
| Existing product baseline | MVP v0.12 |
| Primary source repository | https://github.com/Red-swipe/mvp |
| Planning repository | https://github.com/Red-swipe/MX-7140 |

## Existing MVP — already built

The calculator is not a greenfield project. The external `Red-swipe/mvp` repository contains a working MVP with:

- Shared Python calculation engine supporting 12 modes: Calculate, Complex, Base-N, Matrix, Vector, Statistics, Distribution, Spreadsheet, Table, Equation, Inequality and Ratio.
- HTML, CSS and JavaScript frontend.
- KaTeX rendering and existing Casio-style fonts/LCD presentation.
- Python server entry point: `mvp_server.py`.
- Hundreds of existing tests; historical project notes report 643 passing tests.
- v0.12 used in a real classroom.

The current delivery problem is that it launches through a browser/launcher. It is not yet a standalone Windows desktop product.

**Do not rebuild the engine or the frontend.** Preserve the existing frontend as the UI and the existing Python engine as the calculation layer.

## Productisation goal and order

1. Briefly review the existing MVP repository and record the exact source commit, test baseline, dependencies and server/frontend boundary. This is a short review, not a new multi-week forensic audit.
2. Build `MX-714.exe` as a standalone Windows desktop application with its own window, hidden local server process and proper installer.
3. Evaluate a native Windows WebView2 shell first. The existing HTML/CSS/JavaScript frontend must be hosted in the shell. A Python UI replica previously failed to match the LCD; do not propose another visual rewrite without compelling evidence.
4. Add a licence-ID step as a placeholder only. It accepts arbitrary input and does not enforce or verify a licence. Real Cerberus comes later.
5. Harden the existing engine with a meaningful regression suite targeting approximately 10,000 cases across all 12 modes.
6. Reproduce and fix the known numerical differentiation and integration bugs under regression tests.
7. Jules independently audits the algorithms after the test harness and initial test categories exist.
8. Implement real Cerberus only after desktop delivery and engine hardening.

## Known engine defects to reproduce first

- Numeric differentiation of (x^2) at (x=2) returns approximately `3.99983` instead of `4`.
- Definite integration of `sin(2x) * cos(x)^2` from `0` to `pi/6` returns `Math ERROR`. The exact integral is `7/32 = 0.21875`.

Write failing regression tests before changing either algorithm.

## Desktop-shell constraints

- No Chrome tab.
- No visible server console.
- Own Windows application window.
- Existing frontend, fonts, KaTeX and LCD appearance preserved.
- Python server runs silently in the background, bound to localhost only.
- Reliable readiness detection, startup error handling and clean process shutdown.
- Installer bundles required dependencies and works on a clean Windows machine.
- Licence-ID placeholder is isolated from the later real licensing implementation.

Evaluate WebView2 first (for example, a Python WebView host or a thin native WebView2 host). Choose based on a working proof of concept, including visual fidelity, keyboard/focus behaviour, DPI scaling, startup/shutdown reliability and packaging.

## Regression test policy

- Keep all existing tests and establish their actual current baseline before adding tests.
- Target approximately 10,000 meaningful, categorised cases, not duplicate arithmetic examples.
- Cover parser/expressions, precision, calculus, equation/inequality solving, matrices/vectors, complex numbers, statistics/distributions, Base-N, Table, Spreadsheet, Ratio and cross-mode edge cases.
- Use exact results where possible and high-precision references such as SymPy/mpmath where appropriate. Record expected-value provenance and tolerances.
- Compare representative cases against a real fx-991EX for calculator-specific behaviour. A symbolic library is not automatically an oracle for fx-991EX display/error semantics.
- Every confirmed bug becomes a permanent regression test.

## Cerberus status

**Deferred.** The desktop app initially includes only a licence-ID placeholder that accepts anything. Do not implement real signatures, activation, device binding, expiry enforcement or offline licensing until the desktop application works and the engine-quality programme is complete. Revisit threat model and policy at that stage.

## Timeline

- Exams begin: 2026-12-07.
- Planning only until: 2026-12-21.
- Implementation starts: 2026-12-22.
- See `.planning/ROADMAP.md` for the day-by-day first sprint.

## Repository and workflow

| Field | Value |
|---|---|
| Working source | https://github.com/Red-swipe/mvp |
| Planning repo | https://github.com/Red-swipe/MX-7140 |
| Local planning path | `E:\FORGE\MX-714` |
| Planning branch | `main` |

Workflow:
- Claude: architecture and planning decisions.
- ChatGPT: execution prompts, test strategy and review support.
- Codex / OpenCode / Antigravity / Copilot: implementation.
- Jules: independent algorithm/security audit after test suites exist.
- Git/GitHub: version control and review.

Keep changes small, reviewable and committed. Do not treat planning documentation as implementation progress.
