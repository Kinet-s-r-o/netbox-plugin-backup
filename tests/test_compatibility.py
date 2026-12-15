import unittest

from netbox_config_backup.compatibility import (
    TESTED_SERIES,
    parse_series,
    untested_netbox_version,
)


class CompatibilityTests(unittest.TestCase):
    def test_versions_inside_the_tested_series_raise_no_warning(self):
        for version in ("4.6.0", "4.6.9", "v4.6.3", "4.5.1"):
            with self.subTest(version=version):
                self.assertEqual(untested_netbox_version(version), "")

    def test_newer_series_are_reported_with_their_version(self):
        self.assertEqual(untested_netbox_version("4.7.0"), "4.7.0")
        self.assertEqual(untested_netbox_version(" 5.0.1 "), "5.0.1")
        self.assertEqual(untested_netbox_version("v4.10.2"), "v4.10.2")

    def test_minor_numbers_compare_as_numbers_not_text(self):
        self.assertEqual(untested_netbox_version("4.10.0"), "4.10.0")

    def test_unparseable_versions_do_not_nag(self):
        for version in ("", "unknown", None):
            with self.subTest(version=version):
                self.assertEqual(untested_netbox_version(version), "")
                self.assertIsNone(parse_series(version))

    def test_tested_series_matches_the_declared_minimum(self):
        # Guards the pair: the release is tested on the series it requires at minimum.
        self.assertGreaterEqual(TESTED_SERIES, (4, 6))


if __name__ == "__main__":
    unittest.main()
