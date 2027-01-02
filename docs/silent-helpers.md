# Silent Helpers

> You just opened a project with 30 files. Why so many?

A few of those files are the work.
Most of the others are **silent helpers**.

Silent helpers are usually inherited, copied from another project,
or added by a tool.
They ask for little attention, and they quietly help a project evolve well.
What "well" means depends on the helper.

## The Work

Start here. These files are different in every project.

| File or Folder | What It Holds |
| --- | --- |
| `README.md` | what the project is and how to use it |
| `src/` | the code |
| `tests/` | examples that show the code does what it should |
| `docs/` | the documentation |
| `data/` | the data, when it is small enough to share |
| `pyproject.toml` | the project's name, version, and required packages |

`pyproject.toml` is both: it describes the work, and it can hold settings for helpers.

## Helpers by Question

Some helpers answer more than one question.

| Question | Evolving Well Means | Silent Helpers |
| --- | --- | --- |
| How do people on different computers work together? | only real changes show up | `.gitattributes`, `.editorconfig` |
| What stays out of the project? | no clutter, no secrets | `.gitignore` |
| Will it run on another computer, or next year? | same setup, same result | `.python-version`, `uv.lock` |
| What finds mistakes early? | small problems stay small | `prek.toml`, `.ruff.toml`, `.pytest.toml`, `.github/workflows/` |
| What configures a tool? | everyone gets the same answer | `.ruff.toml`, `.pytest.toml`, `.markdownlint.jsonc`, `zensical.toml`, `.vscode/` |
| What keeps it up to date? | updates arrive in small steps | `.github/dependabot.yml`, `uv.lock` |
| What happens on GitHub? | routine work happens the same way every time | `.github/workflows/`, `.github/dependabot.yml` |
| What changed, and how does the project work? | nobody has to guess | `CHANGELOG.md`, `AGENTS.md` |

Three more files answer questions that people ask about any project.

| Question | Evolving Well Means | File |
| --- | --- | --- |
| What can I do with it? | people reuse it with confidence | `LICENSE` |
| Where did it come from? | people get credit for their work | `CITATION.cff` |
| How can I help make it better? | newcomers can contribute | `CONTRIBUTING.md` |

## Why Professionals Bother

Each helper prevents a problem that someone has already had.

### Working Together

| Helper | How It Helps | Without It |
| --- | --- | --- |
| `.gitattributes` | Git handles line endings the same way for everyone. | Changing one line on a different computer can make every line look changed. |
| `.editorconfig` | Editors that support it use the same indentation and spacing. | Each editor leaves its own formatting changes. |
| `.vscode/` | VS Code suggests the same extensions and shares project settings. | Each person works out the editor setup alone. |

### Staying Clean

| Helper | How It Helps | Without It |
| --- | --- | --- |
| `.gitignore` | Git skips temporary files, local environments, and private files that it lists. | A password file or thousands of generated files can be shared by accident. |

### Repeating the Result

| Helper | How It Helps | Without It |
| --- | --- | --- |
| `.python-version` | Tools such as uv choose the same Python version. | The code runs for one person and fails for another. |
| `uv.lock` | Records the exact version of every package. | A new package version can break a project that nobody changed. |

### Finding Mistakes Early

| Helper | How It Helps | Without It |
| --- | --- | --- |
| `prek.toml` | Runs quick checks before each commit, once its hooks are installed. | Small mistakes are saved, then found later by someone else. |
| `.ruff.toml` | Ruff checks and formats code by the same rules. | People spend reviews discussing style. |
| `.pytest.toml` | pytest finds and runs tests the same way everywhere. | Some tests can be missed without anyone noticing. |
| `.markdownlint.jsonc` | Flags formatting problems in Markdown files. | Lists and tables can look right in one place and broken in another. |
| `.github/workflows/` | GitHub runs the checks again on a clean computer. | "It works on my machine" is the only evidence. |

### Staying Current

| Helper | How It Helps | Without It |
| --- | --- | --- |
| `.github/dependabot.yml` | Suggests updates as pull requests that people can review. | Updates wait until there are many, or until one is urgent. |

### Keeping a Record

| Helper | How It Helps | Without It |
| --- | --- | --- |
| `CHANGELOG.md` | Lists what changed in each version, in plain language. | Users must read the code history to find out. |
| `AGENTS.md` | Tells AI coding tools how the project works. | Each tool guesses. |

### Using, Crediting, and Contributing

| File | Question | Without It |
| --- | --- | --- |
| `LICENSE` | What can I do with it? | Others cannot be sure they have permission. |
| `CITATION.cff` | Where did it come from? GitHub shows it as "Cite this repository". | People guess, or give no credit. |
| `CONTRIBUTING.md` | How can I help make it better? | Every newcomer asks the same questions. |

## Line Endings

Line endings show how silent helpers work together.

A text file marks the end of each line with characters that editors do not show.

| Name | Characters | Traditional Use |
| --- | --- | --- |
| LF | one: line feed | macOS and Linux |
| CRLF | two: carriage return and line feed | Windows |

Mixing them causes trouble.
Git can show every line as changed when only one was,
and a script saved with CRLF can fail on Linux.

**Use LF everywhere.** It works on Windows, macOS, and Linux.
The exceptions are Windows `.bat` and `.cmd` files, which use CRLF.

| Helper | Its Part |
| --- | --- |
| `.editorconfig` | Editors that support it save files with LF. |
| `.gitattributes` | Git stores LF, and gives everyone LF, on every computer. |
| `prek.toml` | Fixes any file that slipped through, before it is committed. |

Run the `prek` checks twice.
The first run may fix files, and then it reports a failure.
The second run confirms that everything passes.

```shell
git add .
uvx prek run --all-files
git add .
uvx prek run --all-files
```

Programs that write files need care, too.
On Windows, Python writes CRLF unless the code asks for LF:

```python
path.write_text(text, encoding="utf-8", newline="\n")
```

Git for Windows often sets `core.autocrlf` to `true`, which converts files to CRLF.
That is fine in a project with these `.gitattributes` rules, because they take priority.

## Other Names

Projects choose different tools for the same job.

| Job | In This Guide | Also Common |
| --- | --- | --- |
| Checks before a commit | `prek.toml` | `.pre-commit-config.yaml` |
| Exact package versions | `uv.lock` | `poetry.lock`, `requirements.txt` |
| Code checks and formatting | `.ruff.toml` | `ruff.toml`, `.flake8`, or a section in `pyproject.toml` |
| Test settings | `.pytest.toml` | `pytest.ini`, or a section in `pyproject.toml` |
| Documentation website | `zensical.toml` | `mkdocs.yml`, `docs/conf.py` |

## When a Helper Speaks Up

Helpers are silent until they find something.
Then a commit may stop, or GitHub may show a red X.

That is the helper doing its job: catching an error is the help.
If it did not catch the error now, someone would find it later,
when it is harder to fix and may already affect other people.

Read the message, fix what it names, and try again.

## Changing a Helper

Most people never need to.
Before changing or deleting one, find out what it prevents.
Many helpers explain themselves in comments at the top of the file.
