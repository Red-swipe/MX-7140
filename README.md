# Mentis MX-714

Desktop calculator built with Python and [pywebview](https://pywebview.flowrl.com/).
A WebView2 window renders the MX-714 body; the static HTML/CSS/JS frontend
forwards every keypress to the Python calculator core over the
`window.pywebview.api` bridge. The core keeps the full calculator state and
evaluates expressions with the bundled engine.

## Run

```powershell
python -m pip install -e .
python -m mx714
```

`-e` is only needed once; edits under `src/mx714` take effect immediately.

## Test

```powershell
python -m pytest
```

## Layout

```
src/mx714/app.py              pywebview window and startup
src/mx714/api.py              JS-to-Python bridge (one method per calculator action)
src/mx714/calculator_core.py  calculator controller and evaluator pipeline
src/mx714/engine/             tokenizer, parser, evaluator, calculus, matrix, ...
src/mx714/ui/                 HTML/CSS/JS frontend and display fonts
tests/unit/                   engine and calculator unit tests
tests/regression/             backend regression suite
pyproject.toml                packaging metadata (src layout, pywebview)
```
