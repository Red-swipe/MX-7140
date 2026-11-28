# MX-7140 Architecture

> Status: Existing MVP architecture is known at a high level. Desktop host selection is pending a short proof of concept.

## Existing system (do not rebuild)

Source of truth: https://github.com/Red-swipe/mvp

- Python calculation engine with 12 modes.
- HTML/CSS/JavaScript frontend.
- KaTeX and existing Casio-style fonts/LCD rendering.
- `mvp_server.py` serves the frontend.
- Existing tests and classroom-used v0.12 baseline.

The current limitation is browser-based launch, not absence of an engine or UI.

## Target desktop architecture

```
MX-714.exe
  └── Windows desktop host (evaluate WebView2 first)
        ├── Own application window
        ├── Embedded existing HTML/CSS/JS frontend
        └── Hidden local Python server process
              └── Existing shared Python engine (12 modes)
```

The desktop host must not open Chrome or show a console window. The server must bind to localhost only, expose a readiness signal, handle startup errors, and terminate cleanly with the host. Static assets must resolve reliably from the installed application directory.

## Shell evaluation

Prototype a small WebView2 host around the unchanged frontend. Candidate implementations may include a Python host such as pywebview or a thin native WebView2 host. Select based on a working comparison of:

- LCD/font/KaTeX visual fidelity.
- Keyboard mapping, focus, key repeat and clipboard behaviour.
- DPI scaling, window sizing and display behaviour.
- Server startup/readiness/shutdown reliability.
- Offline operation and clean-machine installation.
- Installer size, runtime dependencies and maintainability.

Do not recreate the LCD/keypad in PySide, Tkinter or another widget toolkit. A prior Python UI replica failed to match the LCD. Do not rewrite the frontend unless a measured blocker proves the WebView route cannot work.

## Licence placeholder

The first desktop build contains a licence-ID step only. It accepts arbitrary input and does not validate, contact a server, bind a device, enforce expiry or block the calculator. Keep this stub isolated behind a small interface so real Cerberus can replace it later.

## Engine quality

The existing Python engine remains the calculation layer. Build a separate, traceable regression suite targeting approximately 10,000 meaningful cases. Use exact results and high-precision references where appropriate, and compare representative calculator-specific behaviour against a real fx-991EX. Jules audits algorithms after the test harness and initial category suites exist.

## Deferred

Real Cerberus signing, activation, device binding, expiry, grace-period and anti-tamper work is deferred until the desktop app works and engine hardening is complete.

## Related documents

- `MEMORY.md`: current product facts.
- `.planning/ROADMAP.md`: three-phase plan and dated first sprint.
- `.planning/STATE.md`: current project position.
- `.planning/REQUIREMENTS.md`: acceptance requirements.
