# Changelog

<!-- markdownlint-disable MD013 (long line) -->
<!-- markdownlint-disable MD024 (repeated sections) -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

### Added

- `ALL-LEAN` layer with `ci-lean.yml`, `rel.ps1`, and `.markdownlint-cli2.yaml`
  for SE Lean repositories.
- `ALL-IF-PRESENT` folder for files that `pup-up` updates only in repositories
  that already have them.
- Workflow to check that template files kept in more than one layer match.
- `prek.toml` in the `ALL` layer, so that every repository has Git hooks.
  Python and TypeScript layers keep their own.
- Recommendations in `.pytest.toml` and `.ruff.toml` from the
  [Scientific Python Development Guide](https://learn.scientific-python.org/development/)
  for maintaining professional Python projects.
- `CONTRIBUTING.md` in `ALL-PY` and `ALL-PY-SRC`, with the setup steps and the
  optional `pup-sit` commands: a preview, then `--write` to make the changes.
- Note in template file headers on how to keep local changes: add CUSTOM to the
  file name line, and `pup-up` skips updates to that file.
- `pre-release.yml` and `release-pypi.yml` attach SPDX and CycloneDX SBOMs
  to each GitHub Release.
- `REFERENCE.md`, made from the template headers, says what each template does.
  A GitHub Actions check fails when it is out of date.
- `docs/silent-helpers.md` explains which files help with what, and why professionals
  use them, including line endings.
- `data/` has the file descriptions and example repositories from the
  Professional Python Project Explainer, which this repository replaces.

### Changed

- Dependabot opens one pull request for all GitHub Actions updates in a repository.
- `deploy-zensical.yml` uses no caches, so that old files are never published.
- `sbom.yml` uploads four plain JSON files instead of zip files.

### Removed

- `sit.ps1` and `sit.sh`. Use `uvx pup-sit@latest --write`, which works the same on
  Windows, macOS, and Linux.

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
1.2. `CHANGELOG.md`: add section, move unreleased entries, update links
1.3. Update the `Updated:` date in each template file changed

### Task 2. Update and Validate

Recommended on Windows. Keep tools updated and check Markdown (requires extra tooling).

```shell
git update-git-for-windows
uv self update

$env:GITHUB_TOKEN = gh auth token
uvx pup-clean@latest
uvx pup-clean@latest --delete
npx markdownlint-cli2 --fix

# check complexity; no output is good C or below is good
uvx radon cc src -s -a -n C
uvx radon cc src -s -a
uvx radon mi src -s
```

Required. Update GitHub Actions and
pin all action references to specific vx.y.z SHAs.
Then audit the resulting GitHub configuration
for security findings.
Informational/ignored and some suppressed are fine.

```shell
$env:GITHUB_TOKEN = gh auth token

# Special path for templates repo only
uvx pup-up@latest --templates-path . --write

uvx gha-tools@latest autoupdate --pin=all -s specific --write .github/workflows ALL/.github/workflows ALL-PY/.github/workflows ALL-PY-SRC/.github/workflows ALL-PY-SRC-PYPI/.github/workflows ALL-LEAN/.github/workflows templates/workflows

uvx zizmor@latest .github/ ALL/.github/ ALL-PY/.github/ ALL-PY-SRC/.github/ ALL-PY-SRC-PYPI/.github/ ALL-LEAN/.github/
```

When a new layer adds a `.github/workflows` folder, add it to both lists above.

```shell
# Update the template reference.
uv run tools/make_reference.py

uvx cffconvert --validate
```

### Task 3. Commit, push, tag

```shell
git add .
git commit -m "Prepare X.Y.Z"
git push -u origin main
```

Verify actions run on GitHub. After success
the following commands are the equivalent of:

```shell
# git tag vX.Y.Z -m "X.Y.Z"
# git push origin vX.Y.Z
```

```shell
uvx cffconvert --validate
if ($LASTEXITCODE -ne 0) { throw "Repository validation failed" }

$version = (Select-String -Path CITATION.cff -Pattern '^version:\s*"?([^"\s]+)').Matches.Groups[1].Value
if ($LASTEXITCODE -ne 0 -or -not $version) { throw "Cannot read project version" }

$tag = "v$version"

git tag -a $tag -m $version
if ($LASTEXITCODE -ne 0) { throw "Tag creation failed" }

git push origin $tag
```

### Task 4. Verify Publication

Verify that the Actions succeeded.

## Delete an Incorrect Tag (Only As Needed)

Use only to correct an erroneous tag, not to retry a failed workflow.
Do not reuse versions already published to PyPI or archived by Zenodo.

```shell
git tag -d vX.Y.Z
git push origin :refs/tags/vX.Y.Z
```

## Links

[Unreleased]: https://github.com/pup-pack/templates/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/pup-pack/templates/releases/tag/v0.1.0

<!-- markdownlint-enable MD013 (long line) -->
<!-- markdownlint-enable MD024 (repeated sections) --> -->
