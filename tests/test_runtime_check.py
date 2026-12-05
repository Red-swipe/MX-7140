"""Tests for the WebView2 runtime guard (no real registry access)."""

import unittest

from mx714.runtime_check import (
    CLIENT_KEY,
    CLIENT_KEY_WOW6432,
    HKEY_CURRENT_USER,
    HKEY_LOCAL_MACHINE,
    RUNTIME_GUID,
    RUNTIME_LOCATIONS,
    is_webview2_installed,
)


def reader(values):
    """Build a registry reader that only knows the given {(hive, key): pv}."""

    def read_pv(hive, key_path):
        return values.get((hive, key_path))

    return read_pv


class DetectionTests(unittest.TestCase):
    def test_installed_in_64bit_hklm_view(self):
        self.assertTrue(
            is_webview2_installed(reader({(HKEY_LOCAL_MACHINE, CLIENT_KEY): "158.0.4370.45"}))
        )

    def test_installed_in_wow6432node(self):
        self.assertTrue(
            is_webview2_installed(
                reader({(HKEY_LOCAL_MACHINE, CLIENT_KEY_WOW6432): "158.0.4370.45"})
            )
        )

    def test_installed_per_user(self):
        self.assertTrue(
            is_webview2_installed(reader({(HKEY_CURRENT_USER, CLIENT_KEY): "120.0.2210.91"}))
        )

    def test_missing_everywhere(self):
        self.assertFalse(is_webview2_installed(reader({})))

    def test_empty_value_is_not_installed(self):
        self.assertFalse(is_webview2_installed(reader({(HKEY_LOCAL_MACHINE, CLIENT_KEY): ""})))

    def test_whitespace_value_is_not_installed(self):
        self.assertFalse(
            is_webview2_installed(reader({(HKEY_LOCAL_MACHINE, CLIENT_KEY): "   "}))
        )

    def test_zero_version_is_not_installed(self):
        self.assertFalse(
            is_webview2_installed(reader({(HKEY_LOCAL_MACHINE, CLIENT_KEY): "0.0.0.0"}))
        )

    def test_falls_through_bad_key_to_a_good_one(self):
        values = {(HKEY_CURRENT_USER, CLIENT_KEY): "130.0.2849.68"}
        self.assertTrue(is_webview2_installed(reader(values)))

    def test_reader_errors_are_treated_as_missing(self):
        def boom(hive, key_path):
            raise OSError("registry unavailable")

        self.assertFalse(is_webview2_installed(boom))

    def test_locations_match_documented_keys(self):
        self.assertEqual(RUNTIME_GUID, "{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}")
        self.assertEqual(len(RUNTIME_LOCATIONS), 3)
        self.assertIn((HKEY_LOCAL_MACHINE, CLIENT_KEY), RUNTIME_LOCATIONS)
        self.assertIn((HKEY_LOCAL_MACHINE, CLIENT_KEY_WOW6432), RUNTIME_LOCATIONS)
        self.assertIn((HKEY_CURRENT_USER, CLIENT_KEY), RUNTIME_LOCATIONS)


if __name__ == "__main__":
    unittest.main()
