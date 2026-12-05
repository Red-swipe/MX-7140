"""Bridge between the pywebview frontend and Python."""


class Api:
    """Exposed to JS as ``window.pywebview.api``."""

    def press(self, payload):
        # Hook the engine in here later. For now just log it.
        print("key:", payload)
