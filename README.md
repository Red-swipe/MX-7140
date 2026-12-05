# Mentis MX-714

Desktop shell for the Mentis MX-714 calculator. A [pywebview](https://pywebview.flowrl.com/)
window renders the calculator body in Edge WebView2 on Windows; the page is
static HTML/CSS/JS and every keypress is forwarded to Python through the
`window.pywebview.api` bridge.

The LCD is intentionally blank and the engine is not implemented yet — presses
are only logged by `mx714.api.Api.press`.

## Requirements

- Python 3.11 or newer
- On Windows: the Edge WebView2 runtime (preinstalled on Windows 10/11)

## Run

From the project root, using the Microsoft Store Python 3.12 explicitly
(`python` on PATH may point at a different interpreter or venv):

```powershell
python3.12.exe -m pip install -e .
python3.12.exe -m mx714
```

Installing is only needed once (re-run after changing metadata). Editing code
under `src/mx714` does not require reinstalling, because `-e` is an editable
install.

## Project layout

```
pyproject.toml              packaging metadata (src layout, pywebview>=5.0)
README.md
src/mx714/
  __init__.py               package metadata
  __main__.py               entry point: python -m mx714
  app.py                    creates and runs the pywebview window
  api.py                    Api.press(), exposed to JS
  engine/                   calculator engine (empty for now)
  ui/
    index.html
    style.css
    app.js
    fonts/                  ClassWiz CW Display font + OFL licence
tests/                      test suite (empty)
scripts/                    helper scripts (empty)
docs/                       project documentation (empty)
```

The UI is addressed at runtime as `Path(__file__).parent / "ui" / "index.html"`,
so it works from an editable install and from a built wheel alike.
