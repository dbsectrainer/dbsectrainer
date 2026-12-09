# GitHub Profile Audit — Verification Report

**Repository:** [`dbsectrainer/dbsectrainer`](https://github.com/dbsectrainer/dbsectrainer)
**Profile:** <https://github.com/dbsectrainer>
**Audit date:** 2026-11-03 (America/New_York)
**Base commit:** `ee01c1c8c8d2a0a15fb928e5febfa04acc2273fb`
**Initial deployment:** `9e7a61113eb45e2483ce63fb194dbebbf8987deb` (PR #3, squash merge)
**Live verification:** 2026-11-04 (UTC)
**Final status:** **PASS**

---

## 1. Executive summary

This repository is the source of a **GitHub profile README**, not a deployable application. The
profile has no server, database, package manifest, or build step: GitHub renders `README.md`
directly. The audit therefore treated the rendered GitHub profile as the application and verified
the things that can actually break it: content accuracy, links, anchors, badges, images, heading
structure, accessibility, responsive layout, and the published tools the profile advertises.

The profile was in poor repair:

- three links returned HTTP 404;
- the contact and support sections still contained template placeholders;
- two upstream contributions were described as merged when the pull requests were closed
  without merge;
- the table of contents did not reliably scroll on the desktop GitHub profile page;
- the project list was stale and omitted every repository created in 2026;
- six SVG files were unreferenced legacy assets;
- there was no test, validation, or CI setup;
- and all six MCP packages advertised with `npx` commands fail to start from the published npm
  tarballs because `yargs` is not declared as a runtime dependency.

The README was rewritten with current projects, accurate contribution status, working contact
links, explicit anchors, and a two-column project table. A reproducible validation harness,
unit tests, GitHub Actions workflow, local GitHub-Markdown preview, and Playwright screenshot
pipeline were added.

The update was published through the repository's required pull-request workflow: a direct push
to `main` was rejected by the branch ruleset, the commit was moved to `profile-audit-2026-11`,
PR #3 passed its `validate` check, and the PR was squash-merged as `9e7a611`. The live profile was
then verified directly on github.com.

The previously identified external blocker has been resolved. The owner republished all six
MCP packages as `1.0.1` with `yargs` in runtime dependencies; the published packages now complete
an MCP initialize + `tools/list` handshake **6/6**, and the profile documents the working
`npx -y <package>@latest` install pattern.

The profile source, deployment, rendering, and advertised MCP installs pass every check. The
final verdict is **PASS**, with the non-blocking environment and profile-setting limitations
listed in Section 9.

---

## 2. Audit scope and methodology

### In scope

- `README.md` and the six legacy SVG files in the repository root.
- The live profile page at <https://github.com/dbsectrainer> before changes.
- Every external link, badge, and image in the README.
- GitHub profile metadata (name, bio, public repositories).
- The six npm packages and official MCP registry entries named in the README.
- GitHub rendering of the updated README through `POST https://api.github.com/markdown`.
- Desktop (1440 × 900) and mobile (390 × 844) browser checks with Playwright.
- Accessibility with axe-core 4.10.3; console errors; failed requests; image loading; horizontal
  overflow.
- Repository documentation, tests, CI, and commit hygiene.

### Out of scope / not performed

- Modifying or publishing the six external MCP repositories.
- Publishing new npm versions.
- Changing GitHub profile settings (bio, pinned repositories, social links), which require the
  `user` scope and are not stored in this repository.
- Live cloud environments or production data. None of the linked projects was deployed or
  revalidated; the audit only verified the profile's claims against public repository metadata,
  READMEs, pull-request status, and npm/MCP registry listings.

### Method

1. Read the entire repository and inspected git history, including when and why the SVGs became
   unreferenced.
2. Compared the README with the live GitHub profile, the GitHub user API, and the public
   repositories API.
3. Checked every external URL with a browser user agent and recorded HTTP status. Links on
   LinkedIn and npm that intentionally block automation were separately reviewed and allowed
   with a documented reason.
4. Verified GitHub pull-request claims through the GitHub search and pull APIs.
5. Queried the npm registry and the official MCP registry for every advertised package.
6. Ran each published MCP package through an MCP `initialize` + `tools/list` handshake, then
   repeated the handshake with `yargs` supplied explicitly to isolate the failure.
7. Rendered the updated README through GitHub's Markdown API and verified all anchors.
8. Served the preview locally and ran Chromium and WebKit checks, including a real click on each
   table-of-contents link, image loading, console/network capture, axe-core, and a 390 px mobile
   layout.
9. Added regression tests and a CI workflow, then reran all checks.
10. Because the repository blocks direct pushes to `main`, moved the commit to a feature branch,
    opened PR #3, waited for the `validate` check to pass, and merged through the PR workflow.
11. Verified the published profile on github.com with a real browser, including H1 visibility,
    every TOC link, image loading, console/network activity, and the 390 px mobile layout.

Raw evidence is under [`docs/evidence/`](.):

- [`test-results/`](test-results/) — JSON and text results.
- [`build-results/`](build-results/) — GitHub API render, preview HTML, environment.
- [`screenshots/`](screenshots/) — desktop, mobile, section, and before screenshots.

---

## 3. Repository assessment

| Property                   | Finding                                                                                                                                                                             |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Repository type            | GitHub profile README (`dbsectrainer/dbsectrainer`)                                                                                                                                 |
| Stack                      | Markdown, HTML, SVG; Python 3.12 verification tooling                                                                                                                               |
| Entry point                | `README.md`, rendered by GitHub                                                                                                                                                     |
| Application server         | None                                                                                                                                                                                |
| Build step                 | None; GitHub renders the Markdown                                                                                                                                                   |
| Package manager / lockfile | None originally; `requirements-dev.txt` added for the optional browser harness                                                                                                      |
| Tests before audit         | None                                                                                                                                                                                |
| CI before audit            | None                                                                                                                                                                                |
| License                    | No repository license; profile content is personal, so no license was added                                                                                                         |
| Public repositories        | 18 at the time of audit                                                                                                                                                             |
| Live profile name/bio      | Donnivis Baker; “Senior Software Engineer \| Cloud & Security Architect \| DevOps Leader \| Specializing in scalable microservices, secure cloud solutions, and AI/ML integration.” |

The README was 310 lines and the repository contained six SVGs that no longer appeared in any
README. Git history showed the diagrams were removed from the README in an earlier rewrite but
left in the repository root. They included a 2015–2023 career timeline and technology lists that
were not documented elsewhere.

The owner confirmed during the audit that `ai_cloud_dashboard` was deleted and that `controlplane`
will be updated separately by the owner. Both are therefore excluded from the current profile.
The `controlplane` GitHub Pages demo still returned HTTP 200, but the source repository returned
404 at audit time.

---

## 4. Findings and remediation

Severity reflects impact on a visitor or on the accuracy of the public profile.

| ID   | Severity | Finding                                                                                                                                                                                                                                                                         | Evidence                                                                                                                                         | Resolution                                                                                                                                                                                                                                                     |
| ---- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| F-01 | Critical | Three README links returned 404: `ai_cloud_dashboard`, `controlplane`, and `microsoft/generativeai-for-beginners` (wrong slug; the real repository is `microsoft/generative-ai-for-beginners`).                                                                                 | [`baseline-link-check.txt`](test-results/baseline-link-check.txt)                                                                                | Removed the deleted/private projects; fixed the Microsoft URL; owner confirmed `ai_cloud_dashboard` deletion and the pending `controlplane` update.                                                                                                            |
| F-02 | Critical | Contact and support sections used template placeholders: `your.email@example.com`, `https://yourwebsite.com`, `https://www.buymeacoffee.com/yourusername`. The GitHub Sponsors URL redirected to the profile, so the account is not sponsorable.                                | [`baseline-placeholders.txt`](test-results/baseline-placeholders.txt)                                                                            | Replaced with GitHub, LinkedIn, npm, and MCP registry links. Removed the fictional email, website, Buy Me a Coffee, and inactive Sponsors links.                                                                                                               |
| F-03 | Critical | Every advertised MCP `npx` install command failed. Published `1.0.0` tarballs import `yargs`, which is absent from their `dependencies`.                                                                                                                                        | [`mcp-runtime.json`](test-results/mcp-runtime.json), [`mcp-dependency-analysis.txt`](test-results/mcp-dependency-analysis.txt)                   | Owner republished all six as `1.0.1` with `yargs` in runtime dependencies; `npx -y <package>@latest` now completes the MCP handshake 6/6. Profile documents the working pattern.                                                                               |
| F-04 | High     | “Merged PRs”/“Enhanced” claims for Microsoft Data Formulator and MetaGPT were not merged. The Data Formulator Docker PR (#90), MetaGPT Ollama PR (#1735), and ScoutSuite PR (#1695) were all closed without merge. The Generative AI for Beginners PR (#698) was merged.        | [`baseline-contribution-claims.json`](test-results/baseline-contribution-claims.json)                                                            | Rewrote the section as **Merged** vs **Proposed**, explicitly noting the three proposals were closed without merge.                                                                                                                                            |
| F-05 | High     | The original TOC relied on GitHub mapping `#-about-me` to the rendered `#user-content--about-me` anchor. On the desktop profile page the click changed the hash but did not scroll.                                                                                             | [`baseline-live-toc-desktop.json`](test-results/baseline-live-toc-desktop.json), [`baseline-live-toc.json`](test-results/baseline-live-toc.json) | Added explicit `<a id="…">` anchors and TOC links to the rendered `#user-content-…` IDs. Verified all 8 links with real clicks in the preview; verified the prefixed-anchor technique on the live GitHub profile by injecting a temporary link in the browser. |
| F-06 | High     | The README described a “Full-Stack Developer & Technical Architect / AI/ML Security Engineer”, contradicting the public GitHub bio (“Senior Software Engineer / Cloud & Security Architect / DevOps Leader”). The project list was stale and the profile omitted all 2026 work. | Live profile and GitHub user API ([`baseline-contribution-claims.json`](test-results/baseline-contribution-claims.json))                         | Aligned the headline and About section with the public bio; replaced the project list with current, verified repositories.                                                                                                                                     |
| F-07 | Medium   | Nested Markdown under _Enterprise Checklist Dashboard_ rendered “Tech Stack:” and “Why it matters:” as continuations of the preceding bullet, producing a malformed block.                                                                                                      | Pre-change live screenshot [`before/live-profile-desktop.png`](screenshots/before/live-profile-desktop.png)                                      | Replaced the long nested project bullets with a two-column table and short stack lines.                                                                                                                                                                        |
| F-08 | Medium   | Heading hierarchy was H1 → H2 (Table of Contents) → H3 for every main section, so all content sections were semantically subordinate to the TOC.                                                                                                                                | Pre-change README                                                                                                                                | Main sections are now H2 with explicit anchors; one H1; heading-level jumps are checked by the validator.                                                                                                                                                      |
| F-09 | Medium   | Six SVG diagrams were unreferenced and some contained unverified career/technology claims.                                                                                                                                                                                      | [`baseline-svg-references.txt`](test-results/baseline-svg-references.txt) (zero references)                                                      | Moved to [`docs/archive/legacy-svg/`](../archive/legacy-svg/) with an explanation; not part of the rendered profile.                                                                                                                                           |
| F-10 | Medium   | No tests, link checks, secret scan, accessibility check, or CI existed.                                                                                                                                                                                                         | Repository inventory                                                                                                                             | Added a Python validator, 18 unit tests, GitHub Actions, Dependabot, preview renderer, and Playwright evidence harness.                                                                                                                                        |
| F-11 | Low      | The decorative rainbow image had `alt=""` and was auto-wrapped in a link by GitHub, producing an axe `link-name` serious violation.                                                                                                                                             | First axe run in `test-results/axe-results.json` history; fixed result is zero violations                                                        | Gave the image the accessible name “Rainbow divider”.                                                                                                                                                                                                          |
| F-12 | Medium   | No mobile-specific layout check existed; project tables were long and dense.                                                                                                                                                                                                    | Pre-change live mobile screenshot                                                                                                                | Converted Selected Work to two columns, shortened descriptions, and added mobile checks for overflow, images, and tables.                                                                                                                                      |
| F-13 | Low      | The README contained trailing spaces used for visual line breaks and generic marketing metrics that could not be substantiated (“99.9% compliance”, “99.99% availability”, “80% reduction”, “Recognized in Cloud Computing Monthly”).                                           | Pre-change README                                                                                                                                | Removed trailing whitespace and unverifiable claims; kept only claims backed by repository documentation.                                                                                                                                                      |

### MCP republish verification

The initial finding was a release-artifact gap: `mcp-agent-trace-inspector` source had already
been validated and fixed, but the published `1.0.0` tarball predated that change. The owner has
now republished all six packages:

| Package                       | Latest npm | Published  | Official MCP registry | `yargs` in deps | Published runtime |
| ----------------------------- | ---------- | ---------- | --------------------- | --------------- | ----------------- |
| `mcp-agent-trace-inspector`   | `1.0.1`    | 2026-11-04 | `1.0.1`               | Yes             | 13 tools, pass    |
| `mcp-cost-tracker-router`     | `1.0.1`    | 2026-11-04 | `1.0.1`               | Yes             | 15 tools, pass    |
| `mcp-data-pipeline-connector` | `1.0.1`    | 2026-11-04 | `1.0.1`               | Yes             | 7 tools, pass     |
| `mcp-eval-runner`             | `1.0.1`    | 2026-11-04 | `1.0.1`               | Yes             | 10 tools, pass    |
| `mcp-legal-doc-analyzer`      | `1.0.1`    | 2026-11-04 | `1.0.1`               | Yes             | 9 tools, pass     |
| `mcp-server-health-monitor`   | `1.0.1`    | 2026-11-04 | `1.0.1`               | Yes             | 8 tools, pass     |

`npx -y <package>@latest` now completes an MCP initialize + `tools/list` handshake for **6/6**
packages. The earlier `1.0.0` failure, and the `yargs` workaround that isolated it, are retained
as historical evidence in [`mcp-runtime.json`](test-results/mcp-runtime.json),
[`mcp-workaround.json`](test-results/mcp-workaround.json), and
[`mcp-dependency-analysis.txt`](test-results/mcp-dependency-analysis.txt).

---

## 5. Fixes implemented

### Profile content (`README.md`)

- Replaced the “Welcome to My Digital Universe” / “Full-Stack Developer” framing with the public
  professional identity and a concise mission statement.
- Removed the fictional email, website, Buy Me a Coffee, and Sponsors links. Added GitHub,
  LinkedIn, npm, and MCP registry links.
- Rewrote About, Current Focus, and Selected Work around current, public repositories:
  AEGIS, AI Safety & Governance, NIST 800-53 Scanner, Secure GenAI on AWS, ICRAF, and Federal
  Document Triage.
- Added a compact “Also shipped” list for Label Check, Enterprise Checklist Dashboard, Cloud
  Security Best Practices, and Mandarin Pathways, all with live demos where available.
- Replaced the failing MCP install table with repository + npm links. After the `1.0.1`
  republish, added the verified `npx -y <package>@latest` pattern.
- Rewrote Open Source as **Merged** and **Proposed**, with accurate merged/closed status.
- Replaced long nested project bullets with a two-column table and `<br>**Stack:**` lines.
- Added explicit anchors and `#user-content-…` TOC links so navigation does not depend on
  GitHub's client-side emoji-slug handling.
- Changed main section headings from H3 to H2.
- Gave the decorative divider a non-empty accessible name.
- Removed unverifiable percentages, recognition claims, and trailing whitespace.
- Added a collapsed **Repository Verification** section with reproducible commands and a link to
  this report.

### Repository and tooling

| File                                  | Purpose                                                                                                                                                                                          |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `tools/verify_profile.py`             | Structural validator: placeholders, anchors, TOC, heading hierarchy, image alt text, local assets, secret patterns, archived SVG safety, external links, npm/MCP metadata. Writes JSON evidence. |
| `tools/render_preview.py`             | Renders `README.md` through GitHub's Markdown API, verifies every TOC target, downloads the profile snapshot/avatar, and builds a self-contained preview.                                        |
| `tools/capture_screenshots.py`        | Playwright harness: desktop/mobile screenshots, image loading, console/network capture, real TOC clicks, mobile overflow, section crops, axe-core.                                               |
| `tools/audit_mcp_packages.py`         | Verifies npm maintainership and official MCP registry listings; optional published-command and `yargs`-workaround runtime probes.                                                                |
| `tools/mcp_packages.json`             | Package inventory shared by the validator and MCP auditor.                                                                                                                                       |
| `tools/vendor/github-markdown.css`    | Vendored GitHub Markdown CSS (MIT) for the preview.                                                                                                                                              |
| `tests/test_verify_profile.py`        | 18 regression tests for the validator primitives.                                                                                                                                                |
| `Makefile`                            | `check`, `test`, `validate`, `links`, `preview`, `screenshots`, MCP audit targets.                                                                                                               |
| `requirements-dev.txt`                | Playwright 1.55.0 and Pillow 10.4.0 for browser evidence.                                                                                                                                        |
| `.github/workflows/profile-check.yml` | CI: unit tests + structural/link/MCP metadata validation on push and PR. Read-only permissions.                                                                                                  |
| `.github/workflows/refresh-now.yml`   | Weekly now-shipping refresh; opens a PR on `chore/refresh-now` using the `PROFILE_REFRESH_TOKEN` secret. Workflow token is read-only.                                                            |
| `.nvmrc`                              | Pins Node.js 26 LTS for the optional MCP runtime audit.                                                                                                                                          |
| `.github/dependabot.yml`              | Weekly GitHub Actions update PRs.                                                                                                                                                                |
| `.gitignore`                          | Python, virtualenv, node_modules, and artifact ignores.                                                                                                                                          |
| `docs/archive/legacy-svg/`            | The six legacy diagrams plus an explanation of why they are not current claims.                                                                                                                  |
| `docs/evidence/`                      | Screenshots, build output, test output, and this report.                                                                                                                                         |

### Deliberately not changed

- The six external MCP repositories and their package manifests.
- The GitHub profile bio, pinned repositories, and social links. These are account settings, not
  repository content; the profile README now matches the existing bio.
- The `controlplane` and `ai_cloud_dashboard` entries. The owner confirmed the former will be
  updated separately and the latter was deleted.
- No repository license was added; the README is personal content, and a license choice was not
  requested.

---

## 6. Verification environment

| Component  | Version                               |
| ---------- | ------------------------------------- |
| Host       | macOS 27.0.1, arm64                   |
| Python     | 3.12.7                                |
| Node.js    | 26.13.0                               |
| npm        | 11.20.0                               |
| Playwright | 1.55.0                                |
| Chromium   | 140.0.7339.16 (Playwright build 1187) |
| WebKit     | Playwright build 2203                 |
| Pillow     | 10.4.0                                |

Dependency installation was verified with `python3 -m pip install -r requirements-dev.txt`;
the pinned packages were already satisfied. See
[`dependency-install.txt`](build-results/dependency-install.txt).

No secrets or environment variables are required. No AWS, Azure, GCP, npm, or GitHub credentials
were used. `GITHUB_TOKEN` is optional for higher GitHub API rate limits during preview rendering;
it is not read from the repository.

---

## 7. Validation commands and results

### Unit tests

```text
$ python3 -m unittest discover -s tests -v
Ran 18 tests in 0.010s
OK
```

The tests cover TOC parsing, explicit-anchor mapping, missing-anchor detection, heading-level
jumps, image alt requirements, placeholder detection, trailing whitespace, and external URL
deduplication.

### README structure, links, and MCP metadata

```text
$ python3 tools/verify_profile.py --check-links --check-mcp
[PASS] no placeholder content
[PASS] no trailing whitespace
[PASS] TOC anchors resolve: 8 TOC links resolve to 8 anchors
[PASS] heading hierarchy and section anchors: 10 headings, one H1, every H2 anchored and in the TOC
[PASS] images have alt text: 10 images have alt attributes
[PASS] local assets and links exist
[PASS] no committed secrets
[PASS] archived SVG assets are well formed
[PASS] external links resolve: 44 external URLs checked; 9 allowed bot-blocked
[PASS] MCP package metadata: 6 packages found on npm and in the official MCP registry
10/10 checks passed
```

Link check notes:

- LinkedIn returns HTTP 999 and npm profile/package pages return HTTP 403 to non-browser clients.
  These hosts were reviewed individually and are allowed as bot-blocked, not treated as dead.
- The report link under `github.com/dbsectrainer/dbsectrainer/blob/main/` is mapped to the local
  file by the validator and marked “remote publish pending”. It becomes a normal 200 after the
  profile is pushed. The nine allowed entries are seven npm pages, one LinkedIn profile, and that
  local repository link.
- The baseline check found three 404s; the final check found none.

Artifacts:

- [`profile-validation.json`](test-results/profile-validation.json)
- [`final-check.txt`](test-results/final-check.txt)
- [`baseline-link-check.txt`](test-results/baseline-link-check.txt)

### GitHub Markdown rendering

```text
$ python3 tools/render_preview.py
GitHub Markdown API: HTTP 200; rendered 21300 bytes
Preview: docs/evidence/build-results/preview.html
TOC targets: 8; missing: 0
PASS: every TOC target exists in the GitHub-rendered HTML
```

This uses GitHub's actual `/markdown` API, so the HTML is produced by GitHub's parser and
sanitizer. It is not a hand-written mock. The surrounding page chrome is a local harness; the
deployed page is verified separately in **Live deployment verification** below. See
[`render-metadata.json`](build-results/render-metadata.json),
[`readme-rendered.html`](build-results/readme-rendered.html), and
[`preview.html`](build-results/preview.html).

### Browser and accessibility checks

```text
$ python3 tools/capture_screenshots.py
Desktop screenshot: docs/evidence/screenshots/homepage-desktop.png
Mobile screenshot:  docs/evidence/screenshots/homepage-mobile.png
TOC links checked:  8
Axe violations:     0 (0 serious/critical)

PASS: screenshots, images, TOC navigation, mobile layout, console, network, and axe checks
```

| Check                | Result                                          |
| -------------------- | ----------------------------------------------- |
| Desktop viewport     | 1440 × 900, full page 1440 × 3716               |
| Mobile viewport      | 390 × 844, full page 390 × 5923, device scale 1 |
| Console errors       | 0 desktop, 0 mobile                             |
| Failed requests      | 0 desktop, 0 mobile                             |
| HTTP responses ≥ 400 | 0 desktop, 0 mobile                             |
| Images loaded        | 11/11 desktop, 11/11 mobile                     |
| TOC links            | 8/8 exist and scroll to their targets           |
| Horizontal overflow  | 0 px at 390 px                                  |
| axe-core 4.10.3      | 0 violations (WCAG 2.0/2.1/2.2 A/AA tags)       |
| Section crops        | `selected-work.png` and `mcp-servers.png`       |

Artifacts:

- [`screenshot-results.json`](test-results/screenshot-results.json)
- [`axe-results.json`](test-results/axe-results.json)

### Cross-browser check

- **Chromium 140:** pass, as above.
- **WebKit (Playwright build 2203):** pass; no console errors, no failed requests, no broken
  images, and the About Me TOC link scrolled to the target (`scrollY=659`). Screenshot:
  [`homepage-webkit-desktop.png`](screenshots/homepage-webkit-desktop.png).
- **Firefox:** could not launch in this environment. Playwright timed out with
  `sandbox initialization failed: Operation not permitted`. This is an environment/sandbox
  limitation, not a finding about the profile. Firefox remains unverified; see
  [`browser-matrix.json`](test-results/browser-matrix.json).

### MCP package audit

```text
$ python3 tools/audit_mcp_packages.py --metadata
mcp-agent-trace-inspector: npm 1.0.1 ... registry_match=True version=1.0.1
mcp-cost-tracker-router: npm 1.0.1 ... registry_match=True version=1.0.1
mcp-data-pipeline-connector: npm 1.0.1 ... registry_match=True version=1.0.1
mcp-eval-runner: npm 1.0.1 ... registry_match=True version=1.0.1
mcp-legal-doc-analyzer: npm 1.0.1 ... registry_match=True version=1.0.1
mcp-server-health-monitor: npm 1.0.1 ... registry_match=True version=1.0.1

$ python3 tools/audit_mcp_packages.py --runtime
[PASS] mcp-agent-trace-inspector: initialized=True tools=13
[PASS] mcp-cost-tracker-router: initialized=True tools=15
[PASS] mcp-data-pipeline-connector: initialized=True tools=7
[PASS] mcp-eval-runner: initialized=True tools=10
[PASS] mcp-legal-doc-analyzer: initialized=True tools=9
[PASS] mcp-server-health-monitor: initialized=True tools=8

6/6 packages completed the MCP handshake
```

The owner's `1.0.1` republish added `yargs` to runtime dependencies and moved the official MCP
registry entries to `1.0.1`. The earlier `1.0.0` failure remains documented as historical
evidence; the current published-command path passes for all six packages.

Artifacts:

- [`mcp-metadata.json`](test-results/mcp-metadata.json) / [`mcp-metadata.txt`](test-results/mcp-metadata.txt)
- [`mcp-runtime.json`](test-results/mcp-runtime.json) / [`mcp-runtime-published.txt`](test-results/mcp-runtime-published.txt)
- [`mcp-workaround.json`](test-results/mcp-workaround.json) / [`mcp-runtime-workaround.txt`](test-results/mcp-runtime-workaround.txt)
- [`mcp-dependency-analysis.txt`](test-results/mcp-dependency-analysis.txt)

### Live-profile baseline

The pre-change live profile was tested directly on github.com before any local edits:

- Desktop: clicking **About Me** changed the hash to `#-about-me` but left `scrollY` at 0; the
  target existed only as `#user-content--about-me`. Injecting a link to
  `#user-content--key-projects` scrolled to the section (`scrollY=2089`, target top 72 px). This
  confirmed the explicit-anchor fix works on the real profile page.
- Mobile: the same page loaded at 390 px with no horizontal overflow. The plain emoji link
  scrolled on this run, which is why the finding is framed as unreliable rather than universally
  broken. The explicit-anchor approach removes the dependency on that behavior.

Artifacts:

- [`baseline-live-toc-desktop.json`](test-results/baseline-live-toc-desktop.json)
- [`baseline-live-toc.json`](test-results/baseline-live-toc.json)
- [`before/live-profile-desktop.png`](screenshots/before/live-profile-desktop.png)
- [`before/live-profile-mobile.png`](screenshots/before/live-profile-mobile.png)

### Live deployment verification

A direct push to `main` was rejected by the repository ruleset (`GH013: Changes must be made
through a pull request`). The commit was moved to `profile-audit-2026-11`, pushed, and merged
through PR #3. The `validate` GitHub Actions job passed before the merge.

| Item                                                | Result                                                                                                                           |
| --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Pull requests                                       | [#3](https://github.com/dbsectrainer/dbsectrainer/pull/3) and [#7](https://github.com/dbsectrainer/dbsectrainer/pull/7) — merged |
| Merge commits                                       | `9e7a61113eb45e2483ce63fb194dbebbf8987deb` (audit), `cee0a343e5daa7c3750ee7706b458961769fe664` (MCP note)                        |
| CI check                                            | `validate` — pass on PR #3 (10 s) and PR #7 (8 s)                                                                                |
| Live README SHA-256 (post-PR #7 verification)       | `1a5b397e908053998cd22209ffd8daab2b5695c21a056adcee69395527645153`                                                               |
| Local `README.md` SHA-256 (post-PR #7 verification) | `1a5b397e908053998cd22209ffd8daab2b5695c21a056adcee69395527645153`                                                               |

After the `1.0.1` MCP install note was merged in PR #7, the published page was re-checked with a real browser:

```text
$ python3 tools/verify_live_profile.py
Live profile: https://github.com/dbsectrainer
Title: dbsectrainer (Donnivis Baker) · GitHub
H1 visible: True
Images: 10; broken: 0
TOC: 8 links; visible after click: 8
Console/network: desktop 0/0/0; mobile 0/0/0
Mobile layout: {'innerWidth': 390, 'visualWidth': 390, 'clientWidth': 390,
                'scrollWidth': 390, 'articleWidth': 308}
PASS: published profile content, images, TOC, console, network, and mobile layout
```

| Live check                     | Result                                                                                                                                               |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Updated content present        | **Pass** — “Selected Work” and “AEGIS” found in the live article                                                                                     |
| H1 visible on the live profile | **Pass** — “Hi, I'm Donnivis Baker 👋”                                                                                                               |
| Images                         | **10/10 loaded**, 0 broken                                                                                                                           |
| TOC navigation                 | **8/8 links scrolled to a visible target**                                                                                                           |
| Desktop console/network        | **0 errors, 0 failed requests, 0 responses ≥ 400**                                                                                                   |
| Mobile 390 px                  | **0 px overflow**; article width 308 px; 0 console/network errors                                                                                    |
| Accessibility                  | Local GitHub-API preview: **0 axe violations**. Live axe injection was blocked by GitHub's CSP (`script-src`), so the live page was not axe-scanned. |

The live screenshots are from the post-PR #7 run. Clean live captures: [`live-profile-header-desktop.png`](screenshots/live/live-profile-header-desktop.png),
[`live-profile-header-mobile.png`](screenshots/live/live-profile-header-mobile.png), and
[`live-profile-toc-desktop.png`](screenshots/live/live-profile-toc-desktop.png). The full-page and
element captures were not used as primary evidence because GitHub's sticky profile navigation
overlays the top of the README in composite screenshots; the viewport captures show the actual
rendered page without that artifact.

Artifacts:

- [`live-profile-verification.json`](test-results/live-profile-verification.json)
- [`live/live-profile-header-desktop.png`](screenshots/live/live-profile-header-desktop.png)
- [`live/live-profile-header-mobile.png`](screenshots/live/live-profile-header-mobile.png)
- [`live/live-profile-toc-desktop.png`](screenshots/live/live-profile-toc-desktop.png)

### Build, lint, and type checking

There is no compiled application, bundler, linter, or type checker in the original repository.
For the added Python tooling:

```text
$ python3 -m compileall -q tools tests
PASS
$ python3 -c 'yaml.safe_load(...)'
PASS: .github/workflows/profile-check.yml parses
PASS: .github/dependabot.yml parses
```

The custom validator is the Markdown “lint” equivalent for this repository. No ESLint,
TypeScript, or `markdownlint` configuration was added because there is no JavaScript/TypeScript
source; adding a Node toolchain solely for linting a profile README would be disproportionate.
See [`environment.txt`](build-results/environment.txt).

### Security checks

- The validator scans all text files for AWS keys, GitHub/npm tokens, private-key headers, and
  Slack webhooks: no findings.
- Archived SVGs are parsed as XML and rejected if they contain `<script>`, event handlers, or
  external references.
- The GitHub Actions workflow uses `permissions: contents: read`.
- No `.env`, credential file, or generated secret is present in the repository.
- External badge and line images remain third-party requests; they are not vendored and can fail
  if shields.io or raw.githubusercontent.com is unavailable.

### Mobile layout verification

The updated content was checked in two contexts:

- the local GitHub-API preview at 390 px (0 px overflow; full-page screenshot saved);
- the **published github.com profile** at 390 px (`scrollWidth=390`, `articleWidth=308`, 0 px
  overflow, 0 console/network errors).

GitHub's own mobile table CSS is now exercised by the live page. No mobile-rendering limitation
remains.

---

## 8. Screenshots and evidence

| Screenshot                                                                                 | Source                                  | Demonstrates                                                                                                                      |
| ------------------------------------------------------------------------------------------ | --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| [`homepage-desktop.png`](screenshots/homepage-desktop.png)                                 | Local preview, GitHub Markdown API HTML | Updated profile at 1440 px: header, TOC, About, Selected Work, MCP table, Tech Stack, Open Source, contact, verification section. |
| [`homepage-mobile.png`](screenshots/homepage-mobile.png)                                   | Local preview, 390 px viewport          | Mobile layout with no horizontal overflow; sidebar stack; two-column project table; wrapped code block; wrapped badges.           |
| [`toc-navigation.png`](screenshots/toc-navigation.png)                                     | Local preview after a real click        | TOC navigation to Selected Work; proves the anchor target is reached.                                                             |
| [`selected-work.png`](screenshots/selected-work.png)                                       | Crop of desktop preview                 | Current project table and “Also shipped” list.                                                                                    |
| [`mcp-servers.png`](screenshots/mcp-servers.png)                                           | Crop of desktop preview                 | Six MCP servers with repository and npm links; no broken install command.                                                         |
| [`homepage-webkit-desktop.png`](screenshots/homepage-webkit-desktop.png)                   | WebKit preview                          | Second-engine render and TOC navigation.                                                                                          |
| [`live/live-profile-header-desktop.png`](screenshots/live/live-profile-header-desktop.png) | **Live github.com**, post-merge         | Published header, H1, subtitle, TOC, and About opening; actual github.com capture.                                                |
| [`live/live-profile-header-mobile.png`](screenshots/live/live-profile-header-mobile.png)   | **Live github.com**, post-merge, 390 px | Published mobile header and TOC; no overflow.                                                                                     |
| [`live/live-profile-toc-desktop.png`](screenshots/live/live-profile-toc-desktop.png)       | **Live github.com**, after a TOC click  | Published TOC navigation to Selected Work.                                                                                        |
| [`before/live-profile-desktop.png`](screenshots/before/live-profile-desktop.png)           | **Live github.com**, pre-change         | Original profile: stale projects, 404 links, placeholder contact/support, old TOC.                                                |
| [`before/live-profile-mobile.png`](screenshots/before/live-profile-mobile.png)             | **Live github.com**, pre-change         | Original mobile profile.                                                                                                          |

Key images:

<p>
  <img src="screenshots/homepage-desktop.png" alt="Updated profile desktop preview" width="760">
</p>

_Updated profile — desktop preview. The yellow banner identifies it as a local preview; the
Markdown HTML is from GitHub's API._

<p>
  <img src="screenshots/homepage-mobile.png" alt="Updated profile mobile preview" width="260">
</p>

_Updated profile — 390 px mobile preview. No horizontal overflow; 11/11 images loaded._

<p>
  <img src="screenshots/live/live-profile-header-desktop.png" alt="Published GitHub profile header" width="760">
</p>

_Published profile — actual github.com capture after PR #3 was merged. The H1, subtitle, TOC, and
About opening are visible at the top of the live page._

The before screenshots and the live header/TOC screenshots are actual github.com captures. The
full homepage “after” screenshots are local previews (GitHub Markdown API HTML plus a local
profile shell); they are labeled as previews and are not presented as deployed captures. The live
page itself was verified separately with `tools/verify_live_profile.py`.

---

## 9. Remaining issues and limitations

### 9.1 Live profile published and verified (resolved)

The repository blocks direct pushes to `main`. The changes were published through PR #3, which
passed its `validate` workflow and was squash-merged as `9e7a611`. The live README SHA-256 matches
the local file, and the published page passed the live browser checks in the previous section.
The report link in the README now resolves on `main`. No action remains.

### 9.2 MCP packages republished and verified (resolved)

The owner republished all six packages as `1.0.1` with `yargs` in runtime dependencies on
2026-11-04. npm and the official MCP registry both report `1.0.1`, and
`python3 tools/audit_mcp_packages.py --runtime` completes the MCP handshake **6/6**. The profile
now documents `npx -y <package>@latest`. No packaging action remains.

### 9.3 GitHub profile settings not updated

Pinned repositories and the account bio are not files in this repository. The current pinned
repositories are not the strongest projects in the portfolio. Recommended manual changes:

- Pin AEGIS, AI Safety & Governance, NIST 800-53 Scanner, and/or Secure GenAI on AWS.
- Optionally add the MCP servers repository as a pinned item.
- The existing bio is consistent with the new README; no change is required for consistency.

These require GitHub profile settings or a token with the `user` scope. They were not changed.

### 9.4 LinkedIn URL owner-confirmed; auth wall blocks automation

The owner supplied `https://www.linkedin.com/in/donnivis-baker-cissp-pmp/` on 2026-11-03. The URL
returns HTTP 999 and redirects to LinkedIn's auth wall for automated clients, so its public
contents could not be machine-verified. The link is retained as owner-confirmed; remove it if the
profile is not public.

### 9.5 npm web pages block automation

`www.npmjs.com` returns HTTP 403 to non-browser clients. Package existence and maintainership were
verified through the npm registry API instead; six package pages are linked. A human browser can
open them.

### 9.6 Preview vs live captures

The full homepage “after” screenshots are generated by:

1. GitHub's real Markdown API for the HTML; and
2. a local profile shell with GitHub Markdown CSS for the surrounding layout.

They are previews, not github.com captures. The published page was verified separately with
`tools/verify_live_profile.py`; the live header/TOC screenshots are actual github.com captures.
Full-page/element captures of github.com were not used as primary evidence because GitHub's
sticky profile navigation can overlay the top of the README in composite screenshots. The clean
viewport captures avoid that artifact.

### 9.7 Firefox unavailable

Firefox could not launch because the environment denied its sandbox (`sandbox initialization
failed: Operation not permitted`). Chromium and WebKit passed. Firefox compatibility remains
unverified.

### 9.8 GitHub Actions validated on PR #3

The new `Profile checks` workflow ran on PR #3 and its `validate` job passed (18 unit tests +
10/10 structural/link/MCP metadata checks). It will run on future pushes and pull requests. The
local `make check` was also green before merge.

### 9.9 Legacy SVG archive

The six SVGs are archived, not deleted. They are not referenced by the current profile. If the
owner wants to reuse them, they should be updated to match current work and re-added explicitly;
`learning_journey.svg` in particular should not be published because its timeline is not
documented.

### 9.10 No repository license

No license was added. The README and personal diagrams remain all-rights-reserved by default. If
reuse is intended, choose a license deliberately; this audit did not make that decision for the
owner.

---

## 10. Final quality gate

| Gate                             | Result            | Evidence                                                                                       |
| -------------------------------- | ----------------- | ---------------------------------------------------------------------------------------------- |
| Dependencies install             | **PASS**          | `pip install -r requirements-dev.txt`; all pinned requirements satisfied.                      |
| Application starts               | **PASS**          | No server. Live github.com profile returns the updated content; H1 and TOC verified.           |
| Production build                 | **PASS**          | No bundler. PR #3 merged; the live page is the production artifact; GitHub Actions passed.     |
| Type checking                    | **N/A**           | No typed application. Python tooling compiles.                                                 |
| Linting                          | **PASS (custom)** | 10/10 structural checks; no linter was configured in the original repo.                        |
| Existing automated tests         | **PASS**          | 18/18 unit tests.                                                                              |
| Critical profile workflows       | **PASS**          | 8/8 TOC links scroll; links checked; mobile/desktop render.                                    |
| Browser console                  | **PASS**          | Live Chromium: 0 errors/failures. Local WebKit: 0 errors/failures. Firefox unavailable.        |
| API integrations                 | **PASS**          | npm/MCP metadata 6/6; published runtime 6/6 after the 1.0.1 republish.                         |
| Responsive layouts               | **PASS**          | Live 390 px: 0 px overflow, 0 console/network errors; 1440 px live and local preview verified. |
| Screenshots saved                | **PASS**          | Live header/TOC, desktop, mobile, section crops, WebKit, before captures.                      |
| README reflects application      | **PASS**          | 8 TOC sections; current projects; working links; no placeholders.                              |
| Verification report reproducible | **PASS**          | Commands, environment, artifacts, and limitations recorded.                                    |
| No secrets committed             | **PASS**          | Validator secret scan found none.                                                              |
| Remaining issues documented      | **PASS**          | Section 9.                                                                                     |

**Final verdict: PASS.** The profile is published; the live page, links, accessibility, and
responsive layout pass; and all six advertised MCP packages initialize from their published npm
`1.0.1` tarballs. Remaining items are documented non-blocking limitations: Firefox and LinkedIn
cannot be exercised in this environment, profile settings are account-level, and the legacy SVG
archive is intentionally unused.

---

## 11. Reproduce from a clean checkout

```bash
git clone https://github.com/dbsectrainer/dbsectrainer.git
cd dbsectrainer

python3 -m pip install -r requirements-dev.txt
python3 -m playwright install chromium

make check          # unit tests + structure/assets/secrets/links/MCP metadata
make preview        # GitHub Markdown API render + anchor verification
make screenshots    # Chromium desktop/mobile + axe + evidence JSON
make live-check     # verify the published github.com profile + live screenshots

# Optional MCP package audits (network + Node.js required)
make mcp-metadata    # npm + official MCP registry discovery
make mcp-runtime     # verify the published 1.0.1 packages (6/6)
make mcp-workaround  # historical root-cause probe for the 1.0.0 failure
```

`make check` and `make live-check` require network access. `make live-check` checks the deployed
github.com page, so it should be run after a profile change is merged. If GitHub API rate limits
are exhausted, set `GITHUB_TOKEN` for `make preview` only; no token is committed or required for
the profile itself.

---

## 12. Changed files

```text
README.md                                      rewritten
docs/archive/legacy-svg/README.md              added
docs/archive/legacy-svg/*.svg                  moved from repository root (6 files)
tools/verify_profile.py                        added
tools/render_preview.py                        added
tools/capture_screenshots.py                   added
tools/audit_mcp_packages.py                    added
tools/verify_live_profile.py                   added
tools/mcp_packages.json                        added
tools/vendor/github-markdown.css               added (MIT, GitHub Markdown CSS 5.8.1)
tools/vendor/README.md                         added
tests/test_verify_profile.py                   added
Makefile                                       added
requirements-dev.txt                           added
.gitignore                                     added
.github/workflows/profile-check.yml            added
.github/dependabot.yml                         added
docs/evidence/                                 added (screenshots, build output, test output, this report)
docs/evidence/screenshots/live/                added (actual github.com post-merge captures)
docs/evidence/test-results/live-profile-verification.json  added
```

No external repository or production service was modified. The profile README in this repository
was published through PR #3. The recorded MCP probe runs used temporary npm caches and databases
under `/tmp`. No npm package was published. No GitHub profile setting was changed. No other live
data was altered.
---

## 10. 2026-12 refresh — editorial profile, living block, maintainer split

**Change.** `README.md` was rewritten as an editorial profile for 2027: a real H1 and
positioning line, a theme-aware SVG banner, a generated "Now shipping" block, three
outcome-first flagship projects with the rest collapsed under "More projects", the
six-server MCP list, a merged-only open-source note, a plain stack list, and a footer
that keeps the verification report. Maintainer instructions moved to `MAINTAINING.md`;
the profile no longer carries the verification and command runbook.

**Verification (2026-12-09, UTC).**

- `python3 -m unittest discover -s tests -v` — **41 tests pass**, including new coverage
  for TOC-optional validation, `<source srcset>` parsing and asset checking, the
  now-block markers, and the npm/GitHub refresh renderer.
- `python3 tools/verify_profile.py --check-links --check-mcp` — **11/11 checks pass**.
  31 external URLs checked (10 bot-blocked hosts allowed by policy); 6 MCP packages
  found on npm and in the official MCP registry.
- `make preview` — GitHub Markdown API HTTP 200; 8,932 bytes rendered; no unresolved
  anchors.
- `make now` — 15 candidate items in the 365-day window; the top 5 are written with
  absolute dates. With `GITHUB_TOKEN` set, `make now` and `make now-dry` both report
  the block is current and write nothing. The tool makes one GitHub repositories
  request plus six npm requests per run; unauthenticated GitHub API is limited to 60
  requests per hour.
- `make screenshots` — desktop and mobile, light and dark, including the mobile banner
  variants. Axe-core 4.10.3 reports **0 violations (0 serious/critical)**; no broken
  images, console errors, failed requests, or horizontal overflow.

**Corrections.**

- Removed the `dbsectrainer/label-check` link: `https://github.com/dbsectrainer/label-check`
  returns HTTP 404 while its Vercel demo returns HTTP 200. The demo was removed from the
  profile until the repository is public again.
- Dropped the three closed, unmerged upstream PRs from the profile; the merged Microsoft
  PR remains. The audit's contribution-status corrections are unchanged.

**Node.js 26 and scheduled refresh.**

- `make mcp-runtime` on Node.js v26.14.0 (LTS): 6/6 packages completed the MCP
  initialize + tools/list handshake (`docs/evidence/test-results/mcp-runtime.json`).
  README now states "Verified on Node.js 26 LTS"; the per-package minimums are
  unchanged because they come from each package's published `engines.node`.
- Added `.github/workflows/refresh-now.yml`, which proposes refreshes as pull
  requests and needs the `PROFILE_REFRESH_TOKEN` secret (see `MAINTAINING.md`).

**Residual risks.**

- The banner uses repository-root-relative paths (`/assets/banner-*.svg`). GitHub's
  Markdown API returns them unchanged and the local preview resolves them, but the
  live profile page's resolution must be confirmed after merge; `make live-check`
  fails on broken images. Fallback: absolute `raw.githubusercontent.com` URLs.
- Automated refresh is intentionally not scheduled. `main` is protected by an active
  ruleset that requires pull requests, so a `GITHUB_TOKEN` commit would be rejected.
  Run `make now` and open a PR; see `MAINTAINING.md` for the automation options.
- The live profile was not re-verified for this change at the time of writing. Run
  `make live-check` after the merge.
- Firefox remains untested; local browser evidence is Chromium-only.
