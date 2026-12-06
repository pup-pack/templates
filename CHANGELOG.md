# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

---

## [0.1.0] - 2026-12-06

### Added

- Additive template layers: ALL, ALL-PY, ALL-PY-SRC, and ALL-PY-SRC-PYPI,
  applied to repositories by `pup-up`.
- `sit.ps1` (Windows PowerShell 5.1+) and `sit.sh` (macOS and Linux)
  to set up a project in one command; missing `tests/` or `zensical.toml`
  are skipped with a clear note, and `uv audit` and `ty check` report and continue.
- `shape.ps1` and `shape.sh` to list a project's files and folders,
  with optional `shape.config.psd1`.
- Short script headers: who each script is for, what it does,
  and exactly how to run it.
- CI workflow that installs from the committed `uv.lock`, runs hooks,
  type checks, a report-only dependency audit, tests, and a docs build;
  missing tests or docs are skipped with a notice instead of failing.
- Docs deploy workflow with separate build and deploy jobs
  and Pages permissions on the deploy job only.
- GitHub Actions in the template layers pinned to commit SHAs.
- `zensical.toml.template` with copy buttons on code blocks, Previous/Next page links,
  task-list checkboxes, and attribute lists (such as image width).

---

## Notes on Versioning and Releases

- We use **SemVer**:
  - **MAJOR** - breaking changes
  - **MINOR** - backward-compatible
  - **PATCH** - fixes, documentation, tooling
- Versions are driven by git tags. Tag `vX.Y.Z` to release.
- `pup-up` reads templates from `main` unless given `--ref`.

## Release Procedure (Required)

Follow these steps exactly when creating a new release.

### Task 1. Update release metadata (manual edits)

1.1. `CITATION.cff` - update `version` and `date-released`
1.2. CHANGELOG.md: add section, move unreleased entries, update links
1.3. Update the `Updated:` date in each template file you changed

### Task 2. Update and Validate

Run each command from the repository root.

```shell
# Recommended: Keep uv current
uv self update

# Recommended on Windows: Keep git current
git update-git-for-windows

# Update GitHub Actions and pin all action references to immutable SHAs.
# Run once per workflow folder (this repo and every template layer).
uvx gha-tools autoupdate --pin=all -s specific --write .github/workflows
uvx gha-tools autoupdate --pin=all -s specific --write ALL/.github/workflows
uvx gha-tools autoupdate --pin=all -s specific --write ALL-PY/.github/workflows
uvx gha-tools autoupdate --pin=all -s specific --write ALL-PY-SRC/.github/workflows
uvx gha-tools autoupdate --pin=all -s specific --write ALL-PY-SRC-PYPI/.github/workflows
uvx gha-tools autoupdate --pin=all -s specific --write templates/workflows

# Then audit every workflow folder for security findings
uvx zizmor@latest .github/ ALL/.github/ ALL-PY/.github/ ALL-PY-SRC/.github/ ALL-PY-SRC-PYPI/.github/ templates/workflows/
# one informational/ignored and some suppressed are still fine

# Validate CITATION
uvx cffconvert --validate

# Recommended, requires Node.js
npx markdownlint-cli2 --fix
```

When a new layer adds a `.github/workflows` folder, add it to both lists above.

Review the changes (especially action SHA changes), then:

```shell
git add .
git commit -m "your message here"
git push -u origin main
```

### Task 3. Commit, push, tag

```shell
git add .
git commit -m "Prepare X.Y.Z"
git push -u origin main
```

Verify actions run on GitHub. After success:

```shell
git tag vX.Y.Z -m "X.Y.Z"
git push origin vX.Y.Z
```

## Only As Needed (delete a tag)

```shell
git tag -d vX.Z.Y
git push origin :refs/tags/vX.Z.Y
```

## Links

[Unreleased]: https://github.com/pup-pack/templates/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/pup-pack/templates/releases/tag/v0.1.0

<!-- markdownlint-enable MD024 -->
