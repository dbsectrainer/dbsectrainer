# Maintaining this profile

This repository is the source of the GitHub profile README at
<https://github.com/dbsectrainer>. GitHub renders `README.md` directly: there is no
application server and no build step.

## Prerequisites

- Python 3.12+
- Playwright 1.55+ with Chromium for screenshots and accessibility evidence
- Node.js 26 LTS (pinned in `.nvmrc`) only for the optional MCP package audit
- Network access for link, registry, and preview checks
- `GITHUB_TOKEN` is optional; it only raises GitHub API rate limits for
  `make preview` and the repository lookups in `make now`

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m playwright install chromium
```

## Commands

| Command                                                        | What it does                                                               |
| -------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `make check`                                                   | Unit tests plus the README structure, asset, secret, and now-block checks  |
| `make test`                                                    | Unit tests only                                                            |
| `make validate`                                                | README validation plus external links and MCP registry metadata            |
| `make links`                                                   | External link check only                                                   |
| `make preview`                                                 | Render `README.md` through GitHub's Markdown API and build a local preview |
| `make screenshots`                                             | Capture light, dark, and mobile browser evidence with Playwright           |
| `make now`                                                     | Refresh the "Now shipping" block from npm and GitHub data                  |
| `make now-dry`                                                 | Print the "Now shipping" diff without writing                              |
| `make live-check`                                              | Verify the published profile on github.com (after a merge)                 |
| `make mcp-metadata`, `make mcp-runtime`, `make mcp-workaround` | Audit the six MCP packages                                                 |
| `make clean`                                                   | Remove build artifacts and caches                                          |

Validation report, screenshots, and residual risks:
[docs/evidence/verification-report.md](docs/evidence/verification-report.md).

## The "Now shipping" block

`tools/update_now.py` rebuilds the Markdown between `<!-- NOW:START -->` and
`<!-- NOW:END -->` from two public sources:

- the latest npm release of each package in `tools/mcp_packages.json`;
- the most recent push to GitHub repositories already linked from `README.md`.

It uses only the standard library, writes absolute `YYYY-MM-DD` dates so an
unchanged project produces a byte-identical block, and aborts without writing if
any lookup fails. A run makes one GitHub repositories request and six npm
registry requests; set `GITHUB_TOKEN` to raise GitHub's unauthenticated rate
limit. `make now-dry` prints a unified diff instead of editing.

`.github/workflows/refresh-now.yml` runs the refresh every Monday at 13:00 UTC
(and on demand via `workflow_dispatch`). `main` requires pull requests, so the
workflow never pushes to `main`: it validates the rebuilt README, then force-pushes
the `chore/refresh-now` branch and opens a pull request (or updates the open one).
If nothing changed, it exits successfully without a commit.

One-time setup: create a fine-grained personal access token scoped to only
`dbsectrainer/dbsectrainer` with **Contents** and **Pull requests** set to
read/write, and store it as the repository secret `PROFILE_REFRESH_TOKEN`. A PAT is
required because pull requests opened with `GITHUB_TOKEN` do not trigger the
required `Profile checks` workflow. Without the secret the job fails with a clear
error only when there is a change to propose.

Manual refresh still works: run `make now`, review the diff, and open a PR.

## Assets

`assets/banner-light.svg` and `assets/banner-dark.svg` are hand-written,
theme-aware banner art. They use the system font stack, contain no scripts,
event handlers, or external references, and are validated by
`tools/verify_profile.py` alongside the archived diagrams.

## Branch protection and releases

Direct pushes to `main` are rejected. Every change goes through a pull request,
and the `Profile checks` workflow runs unit tests plus `verify_profile.py` on
pushes and pull requests. Conventional commit subjects are used throughout the
history.

## Formatting

Markdown is not run through Prettier. The README is hand-formatted (no padded
tables, no blank-line churn) so a formatter pass does not create noisy diffs in
the profile history. If a formatter is adopted later, add a pinned configuration
and a CI check in the same change.
