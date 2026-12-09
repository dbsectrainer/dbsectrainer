"""Tests for the live-check request filtering (no browser or network)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))

import verify_live_profile as vlp  # noqa: E402

TELEMETRY = "https://api.github.com/_private/browser/stats"


class FailedRequestTests(unittest.TestCase):
    def setUp(self) -> None:
        self.errors = {"console": [], "failed": [], "bad": [], "ignored": []}

    def test_aborted_github_telemetry_is_ignored(self) -> None:
        vlp.record_failed_request(self.errors, TELEMETRY, "net::ERR_ABORTED")
        self.assertEqual(self.errors["failed"], [])
        self.assertEqual(len(self.errors["ignored"]), 1)

    def test_telemetry_failing_for_other_reasons_still_fails(self) -> None:
        vlp.record_failed_request(self.errors, TELEMETRY, "net::ERR_CONNECTION_RESET")
        self.assertEqual(len(self.errors["failed"]), 1)

    def test_aborted_profile_asset_still_fails(self) -> None:
        url = "https://github.com/dbsectrainer/dbsectrainer/raw/main/assets/banner-light.svg"
        vlp.record_failed_request(self.errors, url, "net::ERR_ABORTED")
        self.assertEqual(len(self.errors["failed"]), 1)
        self.assertEqual(self.errors["ignored"], [])


if __name__ == "__main__":
    unittest.main()
