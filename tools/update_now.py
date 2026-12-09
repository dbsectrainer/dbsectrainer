#!/usr/bin/env python3
"""Refresh the README "Now shipping" block from public npm and GitHub data.

Standard library only. The block between <!-- NOW:START --> and <!-- NOW:END -->
is rebuilt from the npm packages in tools/mcp_packages.json and the GitHub
repositories already linked from README.md. Dates are absolute, so an unchanged
set of releases produces a byte-identical block and no commit.

If any lookup fails, nothing is written.

Usage:
    python3 tools/update_now.py
    python3 tools/update_now.py --dry-run
"""

from __future__ import annotations

import argparse
import dataclasses
import difflib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
MCP_CONFIG = ROOT / "tools" / "mcp_packages.json"
START = "<!-- NOW:START -->"
END = "<!-- NOW:END -->"
GITHUB_API = "https://api.github.com"
NPM_REGISTRY = "https://registry.npmjs.org"
NPM_WEB = "https://www.npmjs.com/package"
USER_AGENT = "dbsectrainer-profile-now/1.0"
DEFAULT_WINDOW_DAYS = 365
DEFAULT_MAX_ITEMS = 5
PROJECT_LINK = re.compile(r"https://github\.com/dbsectrainer/([A-Za-z0-9_.-]+)(?=[)\s\"])")


@dataclasses.dataclass(frozen=True)
class Item:
    date: str
    markdown: str
    detail: str


def request_json(url: str) -> dict:
    headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith(GITHUB_API):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"{url} returned HTTP {exc.code}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"{url} is unreachable: {exc.reason}") from exc


def escape_markdown(value: str) -> str:
    for character in ("\\", "[", "]", "|", "`"):
        value = value.replace(character, f"\\{character}")
    return value


def iso_date(value: str) -> str:
    return date.fromisoformat(value[:10]).isoformat()


def linked_repositories(readme_text: str) -> list[str]:
    found = []
    for match in PROJECT_LINK.finditer(readme_text):
        name = match.group(1)
        if name in {"dbsectrainer", "dbsectrainer.github.io"}:
            continue
        slug = f"dbsectrainer/{name}"
        if slug not in found:
            found.append(slug)
    return found


def within(date_text: str, today: date, window_days: int) -> bool:
    return today - date.fromisoformat(date_text) <= timedelta(days=window_days)


def npm_items(packages: list[dict]) -> list[tuple[Item, str]]:
    """Return (latest-release item, repository URL) for each package."""
    releases: list[tuple[Item, str]] = []
    for package in packages:
        name = package["name"]
        data = request_json(f"{NPM_REGISTRY}/{urllib.parse.quote(name)}")
        latest = data.get("dist-tags", {}).get("latest")
        released = data.get("time", {}).get(latest or "")
        if not latest or not released:
            raise RuntimeError(f"npm package {name} has no latest release date")
        url = f"{NPM_WEB}/{name}"
        item = Item(
            date=iso_date(released),
            markdown=f"[**{escape_markdown(name)}** {escape_markdown(latest)}]({url})",
            detail="npm release",
        )
        releases.append((item, package["repo"].rstrip("/")))
    return releases


def filter_npm_releases(
    releases: list[tuple[Item, str]], today: date, window_days: int
) -> tuple[list[Item], set[str]]:
    """Keep releases inside the window.

    Only repositories whose release is shown are excluded from repository
    updates, so a stale release never hides a recent push.
    """
    kept = [(item, repo) for item, repo in releases if within(item.date, today, window_days)]
    return [item for item, _ in kept], {repo for _, repo in kept}


def user_repositories() -> dict[str, dict]:
    """Return every public repository for the profile owner, keyed by full name."""
    repositories: dict[str, dict] = {}
    for page in range(1, 6):
        data = request_json(
            f"{GITHUB_API}/users/dbsectrainer/repos"
            f"?per_page=100&page={page}&sort=pushed&direction=desc"
        )
        if not isinstance(data, list):
            raise RuntimeError("GitHub repositories response was not a list")
        for repository in data:
            repositories[repository["full_name"]] = repository
        if len(data) < 100:
            break
    return repositories


def repository_items(
    slugs: list[str],
    repositories: dict[str, dict],
    repo_urls_with_releases: set[str],
    today: date,
    window_days: int,
) -> list[Item]:
    items: list[Item] = []
    for slug in slugs:
        data = repositories.get(slug)
        if data is None:
            raise RuntimeError(f"linked repository {slug} is missing or not public")
        if data.get("fork") or data.get("archived") or data.get("disabled"):
            continue
        pushed = data.get("pushed_at")
        if not pushed:
            raise RuntimeError(f"repository {slug} has no pushed_at")
        url = (data.get("html_url") or f"https://github.com/{slug}").rstrip("/")
        if url in repo_urls_with_releases:
            continue
        pushed_date = iso_date(pushed)
        if not within(pushed_date, today, window_days):
            continue
        items.append(
            Item(
                date=pushed_date,
                markdown=f"[**{escape_markdown(slug.split('/')[1])}**]({url})",
                detail="repository update",
            )
        )
    return items


def collect(window_days: int) -> list[Item]:
    config = json.loads(MCP_CONFIG.read_text(encoding="utf-8"))
    today = datetime.now(timezone.utc).date()
    npm, released_repos = filter_npm_releases(npm_items(config["packages"]), today, window_days)
    items = npm + repository_items(
        linked_repositories(README.read_text(encoding="utf-8")),
        user_repositories(),
        released_repos,
        today,
        window_days,
    )
    unique = {(item.date, item.markdown): item for item in items}
    return sorted(unique.values(), key=lambda item: (item.date, item.markdown), reverse=True)


def render(items: list[Item], window_days: int, max_items: int = DEFAULT_MAX_ITEMS) -> str:
    ordered = sorted(items, key=lambda item: (item.date, item.markdown), reverse=True)
    if not ordered:
        return f"_No public releases or project updates in the last {window_days} days._"
    lines = [f"- **{item.date}** — {item.markdown} · {item.detail}" for item in ordered[:max_items]]
    lines.append("")
    lines.append(f"_Latest: {ordered[0].date}._")
    return "\n".join(lines)


def replace_block(text: str, block: str) -> str:
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError("README must contain exactly one NOW:START and one NOW:END marker")
    if text.index(START) > text.index(END):
        raise ValueError("NOW:START must appear before NOW:END")
    head, tail = text.split(START, 1)
    _, tail = tail.split(END, 1)
    # Blank line after START matches Prettier, so a refresh never fights the formatter.
    return f"{head}{START}\n\n{block.strip()}\n{END}{tail}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="print a diff instead of writing README.md")
    parser.add_argument("--window-days", type=int, default=DEFAULT_WINDOW_DAYS)
    parser.add_argument("--max-items", type=int, default=DEFAULT_MAX_ITEMS)
    args = parser.parse_args()

    text = README.read_text(encoding="utf-8")
    try:
        items = collect(args.window_days)
        updated = replace_block(text, render(items, args.window_days, args.max_items))
    except Exception as exc:  # noqa: BLE001 - report the actual failure and leave README untouched
        print(f"error: {exc}", file=sys.stderr)
        print("README.md was not modified", file=sys.stderr)
        return 1

    if updated == text:
        print("Now-shipping block is already current; no write")
        return 0
    if args.dry_run:
        diff = difflib.unified_diff(
            text.splitlines(keepends=True),
            updated.splitlines(keepends=True),
            fromfile="README.md",
            tofile="README.md (generated)",
        )
        sys.stdout.writelines(diff)
        return 0
    README.write_text(updated, encoding="utf-8")
    newest = items[0].date if items else "no items in window"
    print(f"Updated Now-shipping block: {len(items)} candidate item(s); latest {newest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
