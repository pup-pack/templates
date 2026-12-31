# Template Reference

<!-- Made by tools/make_reference.py. Do not edit: change the template file instead. -->

What each template file does.
Select a file name to see the file and the reasons for its settings.

[`pup-up`](https://github.com/pup-pack/pup-up) copies these files into a repository.
When a file is in more than one section, the later section that applies is used.

## Every Repository

Layer: `ALL`. Applied to every repository.

<!-- prettier-ignore -->
| File | What It Does |
| --- | --- |
| [`.annotations/annotations.md`](ALL/.annotations/annotations.md) | This project uses structured annotations such as `WHY`, `REQ`, and `OBS` to explain decisions, requirements, and observations in code and configuration files. |
| [`.editorconfig`](ALL/.editorconfig) | Establish a cross-editor baseline so diffs stay clean and formatting is consistent across editors and IDEs. |
| [`.gitattributes`](ALL/.gitattributes) | Keep line endings, diffs, merges, and file classification consistent across Windows, macOS, Linux, GitHub Actions, and other environments. |
| [`.github/.yamllint.yml`](ALL/.github/.yamllint.yml) | Settings for yamllint, which checks YAML files for errors. |
| [`.github/dependabot.yml`](ALL/.github/dependabot.yml) | Dependabot automatically checks for dependency updates and opens pull requests proposing changes. |
| [`.github/workflows/links.yml`](ALL/.github/workflows/links.yml) | Detect broken links in repository files automatically. |
| [`.github/workflows/release-on-tag.yml`](ALL/.github/workflows/release-on-tag.yml) | Publish GitHub Releases for significant version tags. |
| [`.github/workflows/sbom.yml`](ALL/.github/workflows/sbom.yml) | Generate Software Bills of Materials (SBOMs) automatically. |
| [`.gitignore`](ALL/.gitignore) | Keep generated artifacts, local state, secrets, temporary files, machine-specific files, and reproducible build output out of the repository. |
| [`.markdownlint.jsonc`](ALL/.markdownlint.jsonc) | Settings for the VS Code markdownlint extension, which flags Markdown formatting problems while you edit. |
| [`.vscode/ABOUT_THIS_FOLDER.md`](ALL/.vscode/ABOUT_THIS_FOLDER.md) | This folder provides optional configuration for Visual Studio Code (VS Code), a widely used code editor. |
| [`.vscode/extensions.json`](ALL/.vscode/extensions.json) | Recommend a consistent set of tools to everyone working on the project. |
| [`.vscode/settings.json`](ALL/.vscode/settings.json) | Share formatting tools without changing each person's environment. |
| [`AI_USE.md`](ALL/AI_USE.md) | This repository may include work developed with assistance from AI tools, including editor assistants, chat systems, coding agents, or repository agents. |
| [`prek.toml`](ALL/prek.toml) | Catch common problems before they become part of the project. |

## Python Projects

Layer: `ALL-PY`. Added when the repository has a `pyproject.toml`.

<!-- prettier-ignore -->
| File | What It Does |
| --- | --- |
| [`.github/workflows/ci-python-zensical.yml`](ALL-PY/.github/workflows/ci-python-zensical.yml) | Continuous Integration (CI) ensures repository hygiene, dependency validation, and documentation builds. |
| [`.github/workflows/deploy-zensical.yml`](ALL-PY/.github/workflows/deploy-zensical.yml) | Build and deploy documentation to GitHub Pages on pushes to main. |
| [`.vscode/extensions.json`](ALL-PY/.vscode/extensions.json) | Recommend a consistent set of tools to everyone working on the project. |
| [`AGENTS.md`](ALL-PY/AGENTS.md) | This repository uses a uniform, reproducible Python workflow based on `uv` and `pyproject.toml`. |
| [`CONTRIBUTING.md`](ALL-PY/CONTRIBUTING.md) | How to set up the project, check changes, and contribute. |
| [`prek.toml`](ALL-PY/prek.toml) | Catch common problems before they become part of the project. |
| [`zensical.toml`](ALL-PY/zensical.toml.template) | Zensical builds the Markdown files in docs/ into a website in site/. |

## Python Projects with Source Code

Layer: `ALL-PY-SRC`. Added when the repository has a `pyproject.toml` and a `src/` folder.

<!-- prettier-ignore -->
| File | What It Does |
| --- | --- |
| [`.github/workflows/ci-python-zensical.yml`](ALL-PY-SRC/.github/workflows/ci-python-zensical.yml) | Continuous Integration (CI) ensures repository hygiene, Python correctness, testing, and documentation builds. |
| [`.pytest.toml`](ALL-PY-SRC/.pytest.toml) | Keep test discovery, coverage, and validation settings consistent. |
| [`.ruff.toml`](ALL-PY-SRC/.ruff.toml) | Settings for Ruff, which checks and formats Python code. |
| [`.vscode/extensions.json`](ALL-PY-SRC/.vscode/extensions.json) | Recommend a consistent set of tools to everyone working on the project. |
| [`.vscode/settings.json`](ALL-PY-SRC/.vscode/settings.json) | Share formatting tools without changing each person's environment. |
| [`CONTRIBUTING.md`](ALL-PY-SRC/CONTRIBUTING.md) | How to set up the project, check changes, and contribute. |
| [`docs/api.md`](ALL-PY-SRC/docs/api.md.template) | Generated from the docstrings in **src/**. Clear docstrings make this page useful. |
| [`prek.toml`](ALL-PY-SRC/prek.toml) | Catch common problems before they become part of the project. |

## Python Packages on PyPI

Layer: `ALL-PY-SRC-PYPI`. Added when `pyproject.toml` describes a package to publish on PyPI.

<!-- prettier-ignore -->
| File | What It Does |
| --- | --- |
| [`.github/workflows/pre-release.yml`](ALL-PY-SRC-PYPI/.github/workflows/pre-release.yml) | Validate tagged Python package artifacts and generate release SBOMs (Software Bills of Materials) before release. |
| [`.github/workflows/release-pypi.yml`](ALL-PY-SRC-PYPI/.github/workflows/release-pypi.yml) | Publish a tagged Python package release to PyPI. |
| [`.markdownlint-cli2.yaml`](ALL-PY-SRC-PYPI/.markdownlint-cli2.yaml) | Check authored Markdown while ignoring generated output, dependency directories, virtual environments, caches, and build artifacts. |

## Structural Explainability Lean Projects

Layer: `ALL-LEAN`. Added when the repository has the standard SE Lean files and folders.

<!-- prettier-ignore -->
| File | What It Does |
| --- | --- |
| [`.github/workflows/ci-lean.yml`](ALL-LEAN/.github/workflows/ci-lean.yml) | Builds the Lean project from its current source, then checks the compiled proofs, the axioms they use, and the project metadata. |
| [`.markdownlint-cli2.yaml`](ALL-LEAN/.markdownlint-cli2.yaml) | Check authored Markdown while ignoring generated output, dependency directories, virtual environments, caches, and build artifacts. |
| [`rel.ps1`](ALL-LEAN/rel.ps1) | Run every Lean release check before tagging a release. |

## TypeScript Projects

Layer: `ALL-TS`. Copy these by hand. `pup-up` does not apply this layer.

<!-- prettier-ignore -->
| File | What It Does |
| --- | --- |
| [`prek.toml`](ALL-TS/prek.toml) | Catch common problems before they become part of the project. |

## Only If Present

Layer: `ALL-IF-PRESENT`. Updated only in repositories that already have the file. Any other section that has the file is used instead.

<!-- prettier-ignore -->
| File | What It Does |
| --- | --- |
| [`.markdownlint-cli2.yaml`](ALL-IF-PRESENT/.markdownlint-cli2.yaml) | Check authored Markdown while ignoring generated output, dependency directories, virtual environments, caches, and build artifacts. |
