# MX-7140 Roadmap

> Productisation roadmap for an existing, working calculator MVP.
> This is not a greenfield calculator build. Preserve and extend the existing engine and frontend.
> Planning remains frozen until 2026-12-22 because of exams beginning 2026-12-07.

## Product reality

The working MVP lives in [Red-swipe/mvp](https://github.com/Red-swipe/mvp), not in this planning repository.

It already contains:
- A shared Python calculation engine covering 12 modes: Calculate, Complex, Base-N, Matrix, Vector, Statistics, Distribution, Spreadsheet, Table, Equation, Inequality and Ratio.
- An HTML/CSS/JavaScript frontend using KaTeX and the existing Casio-style fonts and LCD presentation.
- `mvp_server.py`, which serves the frontend.
- Hundreds of existing tests (the prior project history reports 643 passing tests).
- v0.12, which has been used in a real classroom.

The current limitation is delivery: the MVP is launched through a browser/launcher rather than as a standalone Windows desktop application.

## Strategic order

1. Review the existing MVP briefly. Do not repeat the historical audit or rebuild completed work.
2. Turn the existing frontend and Python server into a standalone Windows desktop application named `MX-714.exe`, with a proper installer.
3. Add a licence-ID entry step as a non-enforcing placeholder. It accepts any input for now. No real Cerberus dependency.
4. Harden the existing engine with a disciplined regression suite targeting approximately 10,000 meaningful cases, then fix known defects.
5. Have Jules independently audit the algorithms after the test harness and initial regression corpus exist.
6. Implement real Cerberus only after the desktop product and engine-quality work are complete.

## Phase 0 — Existing MVP review (short, time-boxed)

**Status:** Pending; first work session after 2026-12-22  
**Time budget:** 1–2 days maximum

**Goal:** Establish the exact current state of the external MVP repository and identify the safest integration boundary. This is a review, not a greenfield forensic audit.

### Tasks
- Confirm the canonical source branch/tag and exact v0.12 commit.
- Inspect the current launcher, `mvp_server.py`, frontend entry point, static assets, fonts, KaTeX assets, Python dependencies and test command.
- Run the existing test suite unchanged and record the baseline count/results.
- Verify all 12 modes launch and identify any already-known failures.
- Map startup, readiness, shutdown, local HTTP binding and asset paths.
- Record packaging constraints and any source/assets licensing questions as release blockers to resolve before commercial distribution.
- Produce a concise integration note. Do not redesign the frontend or duplicate the engine.

### Exit criteria
- Exact MVP commit and test baseline recorded.
- All 12 modes accounted for.
- Frontend/server startup and shutdown behaviour understood.
- Desktop-shell approach can be tested without modifying or destabilising the source MVP.
- No broad rewrite or repeated audit.

## Phase 1 — Windows desktop application and installer

**Status:** Not started  
**Priority:** First implementation deliverable

**Goal:** Deliver a standalone Windows application called `MX-714.exe` that hosts the existing web frontend in its own application window. There must be no Chrome tab and no visible server console. The installer must work on a clean Windows machine.

### Architecture rule
Evaluate a native Windows WebView shell first. The existing HTML/CSS/JavaScript frontend remains the UI. Do not recreate the calculator screen in PySide widgets, Tkinter, or another drawing toolkit. The previous Python UI replica failed to match the LCD.

Evaluate a small proof of concept using the Windows WebView2 runtime (for example, a Python host such as pywebview or a thin native WebView2 host). Compare startup reliability, keyboard handling, DPI/scaling, window controls, offline operation, packaging size, and lifecycle management. Select the simplest reliable option based on a working prototype, not preference.

### Required behaviour
- Opens in its own resizable or appropriately fixed desktop window.
- Existing LCD, fonts, keypad, layout, KaTeX rendering and all 12 modes remain visually and functionally intact.
- Starts the local Python server silently in the background.
- Uses a safe local-only binding; does not expose the development server to the LAN.
- Waits for server readiness before navigating the WebView.
- Handles startup failure with a useful error rather than a blank window.
- Closes the server process cleanly when the application exits.
- Does not leave orphan server processes or occupied ports.
- Includes a licence-ID screen/step in the installer or first-run flow. For this release it accepts any non-empty or arbitrary value and does not validate, contact a server, or block use. The stub must be isolated so Cerberus can replace it later.
- Produces a proper Windows installer with shortcuts, install/uninstall support and bundled dependencies.
- Installs and runs on a clean Windows test machine without requiring the developer's Python environment.

### Exit criteria
- `MX-714.exe` opens as a standalone desktop window.
- No Chrome tab or visible console appears.
- All 12 modes work through the desktop shell.
- Existing calculator visual fidelity is preserved.
- Installer and uninstaller pass clean-machine tests.
- Licence-ID placeholder is present but has no real enforcement.
- Existing MVP test baseline remains green.

## Phase 2 — Engine regression and mathematical hardening

**Status:** Not started  
**Priority:** After the desktop application is stable

**Goal:** Raise confidence in the existing Python engine through a meaningful, traceable regression corpus targeting approximately 10,000 cases. This is not a rewrite of the engine and not a goal to inflate the test count with trivial arithmetic.

### Test principles
- Preserve the current test suite and add to it; never replace passing coverage with a new count.
- Each test has a category, input, expected result/reference, tolerance where appropriate, and a short explanation.
- Prefer exact rational/symbolic answers when possible.
- Use high-precision references (for example, SymPy/mpmath) for mathematical oracles, with independently checked fixtures for cases where oracle semantics differ from the calculator.
- Compare behaviour with a real Casio fx-991EX for representative cases, especially display rounding, domain/error behaviour, mode-specific conventions and numerical algorithms.
- Do not treat SymPy output as proof of fx-991EX equivalence. Record reference provenance.
- Separate mathematical correctness from calculator-specific formatting and error behaviour.
- Include valid, invalid, boundary, overflow/underflow, precision and regression cases.
- Keep tests deterministic and reproducible. Property-based tests may supplement, not replace, fixed regression fixtures.
- Do not bulk-generate near-duplicate tests merely to reach 10,000.

### Known bugs to reproduce first
1. Numeric differentiation: derivative of (x^2) at (x=2) currently returns approximately `3.99983` instead of `4`. Establish whether this is an algorithm/tolerance/step-size issue and test nearby scales, functions and points.
2. Definite integration: `sin(2x) * cos(x)^2` from `0` to `pi/6` currently returns `Math ERROR`. The exact integral is `7/32 = 0.21875`. Reproduce it, establish the supported calculator syntax and compare with the fx-991EX/reference implementation.

Do not patch either bug before adding a failing regression test that captures it.

### Initial test-category order

| Order | Category | Initial coverage focus |
|---|---|---|
| 1 | Existing baseline and expression parser | Existing 643-test historical baseline where reproducible; tokenisation, precedence, implicit multiplication, parentheses, unary signs, malformed expressions |
| 2 | Numeric precision and arithmetic edges | Fractions, decimals, significant digits, rounding, overflow, underflow, divide-by-zero, domain errors |
| 3 | Calculus | Numeric differentiation, definite/indefinite integration where supported, difficult integrands, limits/step sizes, singularities, interval boundaries |
| 4 | Equation and inequality | Linear, quadratic, polynomial, simultaneous systems, repeated/no/infinite roots, interval/sign boundaries |
| 5 | Matrices and vectors | Dimensions, determinant, inverse, singular matrices, multiplication, dot/cross products, zero vectors |
| 6 | Complex numbers | Rectangular/polar conversions, arguments, conjugates, roots, powers, branch and zero edge cases |
| 7 | Statistics and distributions | One/two-variable statistics, regression, variance/standard deviation conventions, probability distributions and boundary values |
| 8 | Base-N | Binary/octal/decimal/hex conversion, signed values, bitwise operations, width and invalid-input boundaries |
| 9 | Table, spreadsheet and ratio | Generated sequences, cell formulas/references, ranges, ratios, zero denominators and mode-specific edge cases |
| 10 | Cross-mode and adversarial edge cases | State leakage, angle modes, memory, repeated operations, malformed input, precision interactions and historical regressions |

### Indicative 10,000-case allocation

| Category | Target cases |
|---|---:|
| Parser, expression semantics and arithmetic | 1,400 |
| Numeric precision and numeric edge cases | 900 |
| Differentiation and integration | 1,700 |
| Equation and inequality solving | 1,300 |
| Matrix and vector operations | 1,000 |
| Complex numbers | 900 |
| Statistics and distributions | 1,000 |
| Base-N conversions and operations | 500 |
| Table, spreadsheet and ratio | 600 |
| Cross-mode, state and adversarial regressions | 700 |
| **Total target** | **10,000** |

These are planning targets, not quotas. Rebalance based on actual engine complexity and defects. Test quality and oracle validity take priority over hitting the number.

### Jules algorithm audit

Jules reviews the engine after:
- The test harness and reference-fixture format exist.
- The first meaningful category suites are in place.
- Both known bugs have reproducible failing tests.
- The baseline and newly added test results are documented.

Jules should inspect algorithms, numerical stability, domain handling, edge cases, state interactions and discrepancies with calculator behaviour. Jules is an independent reviewer, not the source of expected values. Convert every confirmed finding into a regression test before or alongside its fix. Re-run the full suite after each fix.

### Exit criteria
- Approximately 10,000 meaningful, categorised regression cases, or a documented reason for a smaller high-quality corpus.
- Each numerical fixture has traceable expected-value provenance and justified tolerances.
- Both known bugs fixed and covered by regression tests.
- All 12 modes covered.
- Jules findings triaged; confirmed defects fixed or explicitly deferred with rationale.
- Full existing and new suites pass.

## Phase 3 — Cerberus licensing (later; deliberately deferred)

**Status:** Deferred until Phases 1 and 2 are complete and the desktop build is stable.

**Goal:** Replace the licence-ID placeholder with real licensing. Cerberus must not block the desktop-shell work or engine test programme.

### Scope to revisit at that time
- Signed licence format and Ed25519 verification.
- Campus-level subscription and seat/device policy.
- Expiry, renewal and grace-period behaviour.
- Device identity and reactivation policy.
- Offline verification and clock rollback strategy.
- Private signing-key custody and release/build security.
- Tamper-resistance expectations appropriate to a locally installed desktop application.

Do not treat client-side checks as impossible to patch. Define a proportionate threat model and prioritise operational controls, updates, support and customer relationships alongside technical controls.

### Exit criteria
- Licence issuance and verification tested end to end.
- Expiry, renewal, offline and reactivation cases covered.
- Private key never shipped.
- Jules completes a dedicated security review.
- Existing desktop and calculator regression suites remain green.

---

## Schedule: first implementation sprint

**Until 2026-12-21:** planning only. Exams begin 2026-12-07. Do not start implementation during this period.  
**Implementation starts:** Tuesday, 2026-12-22.

| Date | Day | Work | Deliverable |
|---|---|---|---|
| Dec 22 | 1 | Review the MVP repository, pin v0.12 commit, inspect server/frontend/dependencies, run current tests | Baseline and concise integration map |
| Dec 23 | 2 | Complete short review; prototype WebView2 host options without changing calculator UI | Working shell proof of concept and decision |
| Dec 24 | 3 | Integrate selected shell with existing frontend and server lifecycle | First standalone window |
| Dec 25 | 4 | Fix paths, hidden server startup, readiness checks, shutdown and error handling | Reliable local app lifecycle |
| Dec 26 | 5 | Verify keyboard input, DPI/scaling, resizing, focus, clipboard and all 12 modes | Desktop compatibility checklist |
| Dec 27 | 6 | Add isolated licence-ID placeholder; accept arbitrary input without enforcement | Stub first-run/licence step |
| Dec 28 | 7 | Package executable and installer; bundle runtime/dependencies | First installable build |
| Dec 29 | 8 | Test install, launch, offline operation, upgrade/reinstall and uninstall on clean Windows | Installer QA report |
| Dec 30 | 9 | Fix packaging defects; regression-check frontend and all modes | Desktop release candidate |
| Dec 31 | 10 | Freeze desktop milestone; document build and known limitations | Desktop v0.1 milestone |
| Jan 1 | 11 | Establish test harness, fixtures, categories, oracle/tolerance conventions | Regression test framework |
| Jan 2 | 12 | Capture existing tests and parser/arithmetic/precision baseline; add first new cases | Baseline + first category suites |
| Jan 3 | 13 | Add calculus tests; reproduce numeric derivative and integral defects | Two failing bug reproductions |
| Jan 4 | 14 | Add equation/inequality and matrix/vector tests | Solver and linear algebra suites |
| Jan 5 | 15 | Add complex-number and Base-N tests | Complex and Base-N suites |
| Jan 6 | 16 | Add statistics/distribution tests | Statistics suites |
| Jan 7 | 17 | Add Table, Spreadsheet, Ratio and cross-mode state tests | Remaining mode coverage started |
| Jan 8 | 18 | Fix the two known defects under regression protection; expand edge cases | Bug fixes with permanent tests |
| Jan 9 | 19 | Expand category suites, review oracle quality and coverage gaps | Quality-reviewed test corpus |
| Jan 10 | 20 | Prepare Jules audit brief and request independent algorithm review | Jules-ready audit package |

The schedule is a focused first sprint, not a promise that 10,000 high-quality cases or every fix will be complete by January 10. Continue the test programme until the Phase 2 exit criteria are met.

## Non-negotiable project rules

- The source of truth for the working calculator is [Red-swipe/mvp](https://github.com/Red-swipe/mvp). This repository is its planning/documentation companion.
- Do not claim the engine or 12 modes need to be built from scratch.
- Do not rewrite the frontend or recreate the LCD in a Python widget toolkit.
- Prove a WebView shell before considering a different UI architecture.
- Do not implement real Cerberus before the desktop app and engine hardening are complete.
- Do not fix known bugs without first writing reproducible regression tests.
- Do not inflate test counts with meaningless duplicates.
- Preserve working behaviour; make small, reviewable changes with commits and rollback points.
- Exams run from 2026-12-07; no implementation work before 2026-12-22.
