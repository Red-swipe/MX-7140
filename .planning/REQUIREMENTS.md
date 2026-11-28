# MX-7140 Requirements

> Requirements for productising the existing MVP. The engine and frontend already exist; requirements below focus on preservation, desktop delivery, regression quality and later licensing.

## Desktop application

| ID | Requirement | Acceptance criteria | Priority |
|---|---|---|---|
| DESK-001 | Standalone Windows window | Launches as `MX-714.exe`; no Chrome tab | P0 |
| DESK-002 | Preserve existing frontend | Existing HTML/CSS/JS, KaTeX, fonts, LCD and keypad are used unchanged except necessary integration fixes | P0 |
| DESK-003 | Native shell evaluation | A working WebView2 proof of concept is evaluated before any UI rewrite | P0 |
| DESK-004 | Hidden server lifecycle | Local Python server starts silently, signals readiness, binds localhost only and shuts down cleanly | P0 |
| DESK-005 | All modes operational | All 12 existing modes work inside the desktop host | P0 |
| DESK-006 | Proper installer | Installs on a clean Windows machine with bundled dependencies and creates shortcuts | P0 |
| DESK-007 | Clean uninstall | Removes installed application cleanly without orphan processes | P0 |
| DESK-008 | Licence-ID placeholder | First-run/install flow accepts arbitrary licence ID; no validation or enforcement | P1 |

## Existing engine preservation and quality

| ID | Requirement | Acceptance criteria | Priority |
|---|---|---|---|
| ENG-001 | Preserve existing engine | No greenfield engine rewrite; existing test baseline retained | P0 |
| ENG-002 | Regression suite | Approximately 10,000 meaningful, categorised deterministic cases with traceable expected values | P1 |
| ENG-003 | Calculus defects | Reproduce and fix derivative and integration defects; each has permanent regression tests | P1 |
| ENG-004 | All-mode coverage | Parser, precision, calculus, equations, inequalities, matrices, vectors, complex, statistics, distributions, Base-N, Table, Spreadsheet, Ratio and cross-mode edge cases | P1 |
| ENG-005 | Reference quality | Exact/high-precision references plus representative comparisons against real fx-991EX behaviour; tolerances documented | P1 |
| ENG-006 | Jules algorithm audit | Independent audit after test harness and initial category suites exist; findings triaged and regressions added | P1 |

## Known defect fixtures

- (d(x^2)/dx) at (x=2): current result approximately 3.99983; expected 4.
- (int_0^{pi/6} sin(2x)cos^2(x),dx): currently Math ERROR; exact expected value 7/32 = 0.21875.

## Later Cerberus requirements

These are deliberately deferred until the desktop app and engine hardening are complete.

| ID | Requirement | Acceptance criteria | Status |
|---|---|---|---|
| LIC-001 | Signed licence | Ed25519-signed licence; private key never shipped | Deferred |
| LIC-002 | Campus licence | Campus-level licence scope and seat policy defined | Deferred |
| LIC-003 | Expiry/renewal | Expiry, renewal and grace behaviour specified and tested | Deferred |
| LIC-004 | Device policy | Device identity, transfer and reactivation policy threat-modelled | Deferred |
| LIC-005 | Offline verification | Offline verification and clock rollback strategy tested | Deferred |
| LIC-006 | Independent security review | Jules reviews licensing implementation | Deferred |

## Out of scope for initial desktop milestone

- Real licence validation, activation, expiry or device binding.
- Rewriting the calculator engine.
- Recreating the calculator UI in a Python widget toolkit.
- Mobile/cross-platform versions.
- Cloud sync and automatic payment processing.

See `.planning/ROADMAP.md` for the dated work sequence and phase exit criteria.
