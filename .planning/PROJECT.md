# MX-7140 Project Context

## What this project is

MX-7140 is the Windows desktop productisation of an existing scientific calculator MVP built by Mentis AI. The working MVP is in https://github.com/Red-swipe/mvp. This repository is its planning companion.

## Existing product

The MVP already has a shared Python engine with 12 modes: Calculate, Complex, Base-N, Matrix, Vector, Statistics, Distribution, Spreadsheet, Table, Equation, Inequality and Ratio. It has an HTML/CSS/JavaScript frontend with KaTeX and Casio-style fonts/LCD presentation, served by `mvp_server.py`. It has hundreds of tests (historical notes report 643 passing) and v0.12 has been used in a real classroom.

The current gap is that it launches through a browser/launcher rather than as a standalone desktop app.

## Goal and delivery order

1. Briefly review the existing MVP and pin its exact source commit/test baseline.
2. Build `MX-714.exe` as a standalone Windows window around the existing frontend, using a WebView2 shell proof of concept first. Hide the local server console and manage its lifecycle cleanly. Ship a proper installer.
3. Add a licence-ID placeholder that accepts arbitrary input without enforcement.
4. Harden the existing engine with approximately 10,000 meaningful regression tests across all 12 modes. Reproduce known calculus defects before fixing them.
5. Have Jules audit the algorithms after the test harness and initial suites exist.
6. Implement real Cerberus later, after desktop delivery and engine hardening.

## Known defects

- Numeric derivative of (x^2) at (x=2) returns approximately 3.99983 instead of 4.
- Definite integral of `sin(2x) * cos(x)^2` from 0 to `pi/6` returns Math ERROR; exact result is 7/32 = 0.21875.

Write failing regression tests before fixing either.

## Constraints

- Preserve the existing frontend, LCD, fonts, KaTeX and engine.
- Do not recreate the UI in a Python widget toolkit.
- No Chrome tab or visible server console in the shipped desktop app.
- Local server must bind to localhost and shut down cleanly.
- Licence ID is a non-enforcing stub initially.
- Real Cerberus is deferred.
- No implementation before 2026-12-22 due to exams beginning 2026-12-07.

## Stakeholders and workflow

| Role | Responsibility |
|---|---|
| Product owner | Mentis AI |
| Architecture review | Claude |
| Technical planning and test strategy | ChatGPT |
| Implementation | Codex, OpenCode, Antigravity, Copilot |
| Independent algorithm/security review | Jules |

See `.planning/ROADMAP.md` for the dated first sprint and test-category sequence.
