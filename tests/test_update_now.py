"""Unit tests for tools/update_now.py (no network)."""

from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))

import update_now as un  # noqa: E402


def item(day: str, label: str) -> un.Item:
    return un.Item(
        date=day,
        markdown=f"[{label}](https://example.test/{label})",
        detail="npm release",
    )


class RenderTests(unittest.TestCase):
    def test_empty_state_mentions_window(self) -> None:
        text = un.render([], 365)
        self.assertIn("No public releases", text)
        self.assertIn("365", text)

    def test_sorted_newest_first_and_limited(self) -> None:
        items = [item("2026-01-01", "a"), item("2026-03-01", "c"), item("2026-02-01", "b")]
        text = un.render(items, 365, max_items=2)
        self.assertLess(text.index("2026-03-01"), text.index("2026-02-01"))
        self.assertNotIn("2026-01-01", text)

    def test_latest_date_footer(self) -> None:
        text = un.render([item("2026-03-01", "c")], 365)
        self.assertIn("_Latest: 2026-03-01._", text)

    def test_dates_are_absolute(self) -> None:
        text = un.render([item("2026-03-01", "c")], 365)
        self.assertIn("**2026-03-01**", text)
        self.assertNotIn("days ago", text)


class MarkerTests(unittest.TestCase):
    README = f"# Profile\n\n{un.START}\nold\n{un.END}\n\nFooter\n"

    def test_replace_keeps_surrounding_text(self) -> None:
        updated = un.replace_block(self.README, "- **2026-01-01** — x")
        self.assertTrue(updated.startswith("# Profile\n"))
        self.assertTrue(updated.endswith("\n\nFooter\n"))
        self.assertNotIn("old", updated)

    def test_replace_is_idempotent(self) -> None:
        once = un.replace_block(self.README, "- x")
        twice = un.replace_block(once, "- x")
        self.assertEqual(once, twice)

    def test_block_spacing_matches_prettier(self) -> None:
        updated = un.replace_block(self.README, "- x")
        self.assertIn(f"{un.START}\n\n- x\n{un.END}", updated)

    def test_missing_marker_fails(self) -> None:
        with self.assertRaises(ValueError):
            un.replace_block("# Profile\n", "- x")

    def test_duplicate_marker_fails(self) -> None:
        text = f"{un.START}\na\n{un.END}\n{un.START}\n{un.END}\n"
        with self.assertRaises(ValueError):
            un.replace_block(text, "- x")

    def test_reversed_markers_fail(self) -> None:
        with self.assertRaises(ValueError):
            un.replace_block(f"{un.END}\na\n{un.START}\n", "- x")


class LinkParsingTests(unittest.TestCase):
    def test_linked_repositories_ignores_profile_and_blob_links(self) -> None:
        text = (
            "[profile](https://github.com/dbsectrainer) "
            "[report](https://github.com/dbsectrainer/dbsectrainer/blob/main/docs/evidence/verification-report.md) "
            "[a](https://github.com/dbsectrainer/AEGIS) "
            "[a again](https://github.com/dbsectrainer/AEGIS) "
            "[b](https://github.com/dbsectrainer/b)\n"
        )
        self.assertEqual(
            un.linked_repositories(text),
            ["dbsectrainer/AEGIS", "dbsectrainer/b"],
        )


class RepositoryItemTests(unittest.TestCase):
    today = datetime.now(timezone.utc).date()

    def repository(self, name: str, **overrides) -> dict:
        data = {
            "full_name": f"dbsectrainer/{name}",
            "html_url": f"https://github.com/dbsectrainer/{name}",
            "pushed_at": f"{self.today.isoformat()}T12:00:00Z",
            "fork": False,
            "archived": False,
            "disabled": False,
        }
        data.update(overrides)
        return data

    def test_recent_repository_is_included(self) -> None:
        items = un.repository_items(
            ["dbsectrainer/aegis"],
            {"dbsectrainer/aegis": self.repository("aegis")},
            set(),
            self.today,
            365,
        )
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].detail, "repository update")

    def test_forks_and_archived_repositories_are_skipped(self) -> None:
        repos = {
            "dbsectrainer/fork": self.repository("fork", fork=True),
            "dbsectrainer/old": self.repository("old", archived=True),
        }
        items = un.repository_items(list(repos), repos, set(), self.today, 365)
        self.assertEqual(items, [])

    def test_repositories_with_npm_releases_are_deduplicated(self) -> None:
        repo = self.repository("pkg")
        items = un.repository_items(
            ["dbsectrainer/pkg"],
            {"dbsectrainer/pkg": repo},
            {"https://github.com/dbsectrainer/pkg"},
            self.today,
            365,
        )
        self.assertEqual(items, [])

    def test_missing_repository_is_reported(self) -> None:
        with self.assertRaises(RuntimeError):
            un.repository_items(["dbsectrainer/gone"], {}, set(), self.today, 365)


class NpmWindowTests(unittest.TestCase):
    today = datetime(2026, 12, 9, tzinfo=timezone.utc).date()
    recent = (item("2026-12-01", "recent"), "https://github.com/dbsectrainer/recent")
    stale = (item("2024-01-01", "stale"), "https://github.com/dbsectrainer/stale")

    def test_releases_outside_window_are_dropped(self) -> None:
        items, repos = un.filter_npm_releases([self.recent, self.stale], self.today, 30)
        self.assertEqual(items, [self.recent[0]])
        self.assertEqual(repos, {self.recent[1]})

    def test_stale_release_does_not_hide_repository_updates(self) -> None:
        _, repos = un.filter_npm_releases([self.stale], self.today, 30)
        self.assertNotIn(self.stale[1], repos)

    def test_no_releases_in_window_yields_empty_state(self) -> None:
        items, _ = un.filter_npm_releases([self.stale], self.today, 1)
        self.assertIn("last 1 days", un.render(items, 1))


if __name__ == "__main__":
    unittest.main()
