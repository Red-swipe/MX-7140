"""Mentis MX-714 | pywebview frontend.

Only the calculator body is rendered. The LCD is blank and the keypad
just reports presses to Python (see :class:`mx714.api.Api`).
"""

from pathlib import Path

import webview

from .api import Api

UI_INDEX = Path(__file__).parent / "ui" / "index.html"

# Calculator shell is 322px wide + 24px body padding on each side. The window
# frame (title bar and borders) sits outside the page, so the extra room below
# keeps the whole keypad visible at 125% display scaling.
WIN_WIDTH = 388
WIN_HEIGHT = 784


def main():
    webview.create_window(
        title="Mentis MX-714",
        url=str(UI_INDEX),
        js_api=Api(),
        width=WIN_WIDTH,
        height=WIN_HEIGHT,
        resizable=False,
        background_color="#a7a7a7",
    )
    webview.start()


if __name__ == "__main__":
    main()
