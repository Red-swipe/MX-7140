"""Frozen-build entry point — the PyInstaller equivalent of ``python -m mx714``.

PyInstaller cannot use ``src/mx714/__main__.py`` directly because its relative
import (``from .app import main``) has no parent package when the script is run
as ``__main__``. This shim imports the installed package absolutely instead.
"""

from mx714.app import main

if __name__ == "__main__":
    main()
