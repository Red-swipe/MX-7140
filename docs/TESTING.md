# docs/TESTING.md — MX-714 Testing Strategy

> This document defines the testing requirements for MX-714.
> Mathematical correctness is non-negotiable. All changes to calculation logic require regression test coverage before merging.
>
> **Note:** Specific test framework selection is TBD, pending architecture decisions in Phase 3.

---

## Guiding Principles

1. **Mathematical correctness is the highest priority.** A calculator that produces wrong answers is worse than no calculator.
2. **Regression first.** Before any test is added, the baseline behaviour of `casio_mvp` must be established. No feature is "done" unless it matches the baseline.
3. **No test, no merge.** For calculator engine and licensing code, no PR merges without passing tests.
4. **Phase-gated testing.** Tests for undecided architecture are not written until architecture is decided in Phase 3.

---

## Calculator Engine Tests

### Mathematical Correctness
Every mathematical operation supported by the Casio fx-991EX must be tested with:
- Standard inputs producing known correct results
- Boundary values (minimum and maximum representable values)
- Results that require rounding (verify rounding matches Casio behaviour)
- Intermediate precision (verify internal precision matches Casio)

### Operations to Cover
| Category | Examples |
|---------|---------|
| Arithmetic | Addition, subtraction, multiplication, division, integer division, remainder |
| Powers and roots | `x²`, `x³`, `xⁿ`, `√x`, `³√x`, `ⁿ√x` |
| Logarithms | `ln`, `log` (base 10), `log_b(x)` |
| Trigonometry | `sin`, `cos`, `tan`, `sin⁻¹`, `cos⁻¹`, `tan⁻¹` |
| Hyperbolic | `sinh`, `cosh`, `tanh`, and inverses |
| Exponential | `eˣ`, `10ˣ` |
| Constants | `π`, `e`, physical constants |
| Fractions | Fraction entry, conversion, simplification |
| Complex numbers | Entry, arithmetic, polar/rectangular conversion |
| Statistics | Mean, standard deviation, regression |
| Matrix | Entry, arithmetic, determinant, inverse |
| Integration | Numerical integration within display limits |
| Combinatorics | `nPr`, `nCr`, `x!` |

### Edge Cases (Mandatory)
| Case | Expected Behaviour |
|------|------------------|
| Division by zero | Display `Math ERROR` (Casio-equivalent message) |
| Overflow | Display `Math ERROR` |
| Underflow | Display `0` or appropriate denormal representation |
| Square root of negative | Display `Math ERROR` (in real mode) |
| `log(0)` or `log(-x)` | Display `Math ERROR` |
| `tan(90°)` | Display `Math ERROR` |
| `0^0` | Display `1` (Casio behaviour) |
| Very long expressions | Correct evaluation without truncation error |
| Chained operations | Correct operator precedence |

---

## Regression Behaviour

### Baseline Establishment (Phase 2)
- During Phase 2 audit, a regression baseline is captured from `casio_mvp`
- The baseline records the output of every supported operation with a fixed set of inputs
- This baseline is stored as a test fixture — it becomes the ground truth

### Regression Suite (Phase 4)
- Every test in the regression suite must pass on the first implementation
- Any change to the calculation engine must not break any existing regression test
- Regression tests are run automatically on every commit to the calculator engine module

### Parity with Casio fx-991EX
- Where the physical Casio device produces a specific result, MX-714 must produce the same result
- Discrepancies must be documented, reviewed by Claude, and either fixed or formally accepted with rationale

---

## Mode-Specific Behaviour

The calculator operates in multiple angle modes. Each mode must be explicitly tested:

| Mode | Test Requirement |
|------|----------------|
| Degrees (DEG) | `sin(30)` = 0.5, `cos(90)` = 0, etc. |
| Radians (RAD) | `sin(π/6)` = 0.5, `cos(π/2)` ≈ 0, etc. |
| Gradians (GRA) | `sin(100g)` = 1, `cos(100g)` = 0, etc. |

Mode switching must be tested:
- Mode changes immediately affect subsequent calculations
- Mode state is preserved correctly across operations
- Display correctly indicates current mode

---

## User Interface Tests

### Keypad Interaction
- Every physical button on the Casio fx-991EX must have a corresponding key interaction in MX-714
- Key press → correct input character or operation
- Shift and Alpha modifier keys modify the correct subsequent key
- Multi-character inputs (e.g., `sin(`) build correctly from key presses

### LCD Rendering
- Display renders input expression correctly as entered
- Display renders result correctly after `=`
- Multi-line display (input line + result line) updates correctly
- Display clears correctly on `AC` and `C`
- Cursor behaviour matches Casio (position, insert mode)

### Mode Switching
- Switching calculation mode (COMP, STAT, MATRIX, etc.) correctly changes available functions
- Mode indicator on display updates correctly
- Switching back and forth between modes preserves correct state

---

## Desktop Integration Tests

### Window Management
- Application launches to correct size
- Window resizing behaviour (fixed size or bounded resize — TBD per architecture)
- Application appears in taskbar correctly

### Keyboard Input
- Physical keyboard keys map to correct calculator buttons
- Key combinations (Shift, etc.) work as expected

### Clipboard
- If clipboard support is included, copy of result works correctly
- Paste behaviour is safe (no arbitrary expression injection)

---

## Licensing Tests

All licensing scenarios must be tested before Phase 6 merges:

| Scenario | Expected Behaviour |
|---------|------------------|
| Valid active licence | Application launches normally |
| Licence not present | Application shows activation prompt or locks |
| Licence expired (within grace) | Application launches with grace period warning |
| Licence expired (past grace) | Application locks with clear expiry message |
| Wrong device fingerprint | Application locks with device mismatch message |
| Tampered licence file | Application locks after signature verification failure |
| Corrupted licence file | Application locks with appropriate error |
| Valid licence for future date | Application launches normally (not pre-emptively locked) |

---

## Installer Tests

| Test | Requirement |
|------|------------|
| Clean installation | All files installed, registry entries correct, application launches |
| Upgrade installation | Previous version replaced, settings preserved (if applicable) |
| Clean uninstallation | All files removed, registry entries cleaned, no orphaned files |
| Install to non-default path | Application functions correctly from custom install path |
| Installer on clean machine | No pre-existing dependencies required |

---

## Security Tests

| Test | Requirement |
|------|------------|
| Cryptographic verification | Known valid signature passes; known invalid signature fails |
| Fingerprint stability | Same machine produces same fingerprint across reboots |
| Fingerprint mismatch | Incorrect fingerprint in licence causes lock |
| Signature with wrong key | Licence signed by wrong key is rejected |
| Tampered licence payload | Any byte change to signed payload causes rejection |
| Expression injection attempt | Malicious input does not execute code or crash |

---

## Test Framework

> **TBD** — The specific test framework will be selected in Phase 3 after architecture decisions are made.

Requirements for the chosen framework:
- Supports automated regression testing of a mathematical engine
- Can be integrated into CI/CD (GitHub Actions)
- Supports fixture-based testing (baseline comparison)
- Can test both the calculation engine in isolation and the integrated application
