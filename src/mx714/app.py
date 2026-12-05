"""Mentis MX-714 | pywebview frontend.

Only the calculator body is rendered. The LCD is blank and the keypad
just reports presses to Python (see :class:`mx714.api.Api`).
"""

import sys
from pathlib import Path
from typing import NoReturn

import webview

from .api import Api
from .runtime_check import is_webview2_installed, show_webview2_required

UI_INDEX = Path(__file__).parent / "ui" / "index.html"
ICON = Path(__file__).resolve().parents[2] / "raw_assets" / "Logo_app.ico"

# Calculator shell is 322px wide + 24px body padding on each side. The window
# frame (title bar and borders) sits outside the page, so the extra room below
# keeps the whole keypad visible at 125% display scaling.
WIN_WIDTH = 388
WIN_HEIGHT = 784


def _abort_missing_runtime() -> NoReturn:
    """Tell the user the WebView2 runtime is required, then exit non-zero."""
    show_webview2_required()
    raise SystemExit(1)


def main():
    # Windows-only: the app is rendered by the Edge WebView2 engine.
    if sys.platform == "win32" and not is_webview2_installed():
        _abort_missing_runtime()

    webview.create_window(
        title="Mentis MX-714",
        url=str(UI_INDEX),
        js_api=Api(),
        width=WIN_WIDTH,
        height=WIN_HEIGHT,
        resizable=False,
        background_color="#a7a7a7",
    )

    try:
        # The frozen build carries the icon on the exe itself; the source tree
        # finds the original asset next to it.
        webview.start(
            gui="edgechromium",
            icon=str(ICON) if ICON.is_file() else None,
        )
    except webview.WebViewException:
        # Never surface a raw traceback for a failed engine start.
        _abort_missing_runtime()


if __name__ == "__main__":
    main()
