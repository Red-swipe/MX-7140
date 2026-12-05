"""Detect the Microsoft Edge WebView2 Evergreen runtime.

Registry locations follow Microsoft's documented detection method:

    https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/distribution
    #detect-if-a-webview2-runtime-is-already-installed

The runtime counts as installed when any documented ``pv`` value exists and is
neither an empty string nor ``0.0.0.0``.
"""

from __future__ import annotations

import ctypes
import sys
from typing import Callable, Optional

RUNTIME_GUID = "{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}"

# Per-machine installs live under WOW6432Node on 64-bit Windows and under
# SOFTWARE on 32-bit Windows, so both paths are probed.
CLIENT_KEY = rf"SOFTWARE\Microsoft\EdgeUpdate\Clients\{RUNTIME_GUID}"
CLIENT_KEY_WOW6432 = rf"SOFTWARE\WOW6432Node\Microsoft\EdgeUpdate\Clients\{RUNTIME_GUID}"

HKEY_LOCAL_MACHINE = 0x80000002
HKEY_CURRENT_USER = 0x80000001

RUNTIME_LOCATIONS = (
    (HKEY_LOCAL_MACHINE, CLIENT_KEY),
    (HKEY_LOCAL_MACHINE, CLIENT_KEY_WOW6432),
    (HKEY_CURRENT_USER, CLIENT_KEY),
)

DOWNLOAD_URL = "https://developer.microsoft.com/microsoft-edge/webview2/"
MESSAGE_TITLE = "Mentis MX-714"

#: ``(hive, key_path) -> pv value or None``; injectable for tests.
RegistryReader = Callable[[int, str], Optional[str]]


def _read_pv(hive: int, key_path: str) -> Optional[str]:
    """Return the ``pv`` string stored under *hive*\\*key_path*, or None."""
    try:
        import winreg
    except ImportError:  # not Windows
        return None

    # The 64-bit view is required for the literal WOW6432Node path; fall back
    # to the default view for machines without WOW64.
    for flag in (winreg.KEY_WOW64_64KEY, 0):
        try:
            with winreg.OpenKey(hive, key_path, 0, winreg.KEY_READ | flag) as key:
                value, _kind = winreg.QueryValueEx(key, "pv")
                return str(value)
        except OSError:
            continue
    return None


def is_webview2_installed(read_pv: RegistryReader = _read_pv) -> bool:
    """Return True when the Evergreen WebView2 runtime is installed."""
    for hive, key_path in RUNTIME_LOCATIONS:
        try:
            value = read_pv(hive, key_path)
        except Exception:  # a broken registry read must not crash startup
            continue
        if value is None:
            continue
        version = value.strip()
        if version and version != "0.0.0.0":
            return True
    return False


def show_webview2_required() -> None:
    """Show a native message box asking the user to install the runtime."""
    if sys.platform != "win32":
        return

    message = (
        "Mentis MX-714 requires the Microsoft Edge WebView2 Runtime, which is\n"
        "not installed on this computer.\n\n"
        "Download and install the Evergreen runtime from:\n"
        f"{DOWNLOAD_URL}\n\n"
        "Then start Mentis MX-714 again."
    )
    MB_OK = 0x00000000
    MB_ICONERROR = 0x00000010
    MB_SETFOREGROUND = 0x00010000
    ctypes.windll.user32.MessageBoxW(
        None, message, MESSAGE_TITLE, MB_OK | MB_ICONERROR | MB_SETFOREGROUND
    )
