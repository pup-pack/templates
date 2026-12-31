"""Make REFERENCE.md, which lists every template and what it does.

Each description comes from the template itself, so there is nothing else to edit.

Run from the repository root:

    uv run tools/make_reference.py
    uv run tools/make_reference.py --check
"""

# WHY: Use only the standard library, so that this runs without a project.

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
REFERENCE = ROOT / "REFERENCE.md"

# REQ: Every ALL* folder that contains templates MUST be listed here.
# OBS: pup-core decides which repositories receive each layer.
LAYERS = {
    "ALL": ("Every Repository", "Applied to every repository."),
    "ALL-PY": (
        "Python Projects",
        "Added when the repository has a `pyproject.toml`.",
    ),
    "ALL-PY-SRC": (
        "Python Projects with Source Code",
        "Added when the repository has a `pyproject.toml` and a `src/` folder.",
    ),
    "ALL-PY-SRC-PYPI": (
        "Python Packages on PyPI",
        "Added when `pyproject.toml` describes a package to publish on PyPI.",
    ),
    "ALL-LEAN": (
        "Structural Explainability Lean Projects",
        "Added when the repository has the standard SE Lean files and folders.",
    ),
    "ALL-TS": (
        "TypeScript Projects",
        "Copy these by hand. `pup-up` does not apply this layer.",
    ),
    "ALL-IF-PRESENT": (
        "Only If Present",
        (
            "Updated only in repositories that already have the file. "
            "Any other section that has the file is used instead."
        ),
    ),
}

INTRO = """\
# Template Reference

<!-- Made by tools/make_reference.py. Do not edit: change the template instead. -->

What each template file does.
Select a file name to see the file and the reasons for its settings.

[`pup-up`](https://github.com/pup-pack/pup-up) copies these files into a repository.
When a file is in more than one section, the later section that applies is used.
"""

COMMENT = re.compile(r"^(?:#|//)\s?")
RULE = re.compile(r"^\s*=+\s*$")
NOTE = re.compile(r"^\s*(WHAT|WHY|REQ|OBS|ALT|HOW|SEE|CUSTOM):\s*(.*)$")


def header_lines(text: str, suffix: str) -> list[str]:
    """Return the first comment block of a file, without comment marks."""
    if suffix == ".ps1":
        block = re.search(r"<#(.*?)#>", text, re.DOTALL)
        return block.group(1).splitlines() if block else []

    lines: list[str] = []
    for line in text.strip().splitlines():
        if not COMMENT.match(line):
            break
        lines.append(COMMENT.sub("", line))
    return lines


def read_note(lines: list[str], label: str) -> str:
    """Return the first note with this label, joined into one line."""
    words: list[str] = []
    for line in lines:
        note = NOTE.match(line)
        if words and (note or not line.strip() or RULE.match(line)):
            break
        if note and note.group(1) == label:
            words.append(note.group(2))
        elif words:
            words.append(line.strip())
    return " ".join(words).strip()


def opening_paragraph(text: str) -> str:
    """Return the first paragraph of a Markdown file after its title."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    for block in re.split(r"\n\s*\n", text):
        paragraph = block.strip()
        if paragraph and not paragraph.startswith(("#", ">", "```", ":::")):
            return " ".join(paragraph.split())
    return ""


def describe(path: Path) -> str:
    """Return what a template does, in the template's own words."""
    text = path.read_text(encoding="utf-8")
    # WHY: The note about CUSTOM is in every header and describes no file.
    text = re.sub(r"REQ: To keep local changes,", "", text)
    suffix = Path(path.name.removesuffix(".template")).suffix

    if suffix == ".md":
        comment = re.search(r"<!--(.*?)-->", text, re.DOTALL)
        lines = comment.group(1).splitlines() if comment else []
        return read_note(lines, "WHAT") or opening_paragraph(text)

    lines = header_lines(text, suffix)
    return (
        read_note(lines, "WHAT") or read_note(lines, "WHY") or read_note(lines, "REQ")
    )


def make_reference() -> tuple[str, list[str]]:
    """Return the page and a list of problems to fix."""
    problems: list[str] = []
    sections = [INTRO]

    for folder in sorted(ROOT.glob("ALL*")):
        has_files = any(path.is_file() for path in folder.rglob("*"))
        if has_files and folder.name not in LAYERS:
            problems.append(f"{folder.name}: add this layer to {Path(__file__).name}")

    for layer, (title, note) in LAYERS.items():
        rows = []
        files = (path for path in (ROOT / layer).rglob("*") if path.is_file())
        for path in sorted(files, key=lambda p: p.relative_to(ROOT).as_posix()):
            link = path.relative_to(ROOT).as_posix()
            name = path.relative_to(ROOT / layer).as_posix().removesuffix(".template")
            description = describe(path)
            if not description:
                problems.append(f"{link}: add a WHAT note to the header")
            cell = description.replace("|", "\\|")
            rows.append(f"| [`{name}`]({link}) | {cell} |")

        if not rows:
            problems.append(f"{layer}: has no files")
        table = "\n".join(["| File | What It Does |", "| --- | --- |", *rows])
        sections.append(f"## {title}\n\nLayer: `{layer}`. {note}\n\n{table}\n")

    return "\n".join(sections), problems


def main() -> int:
    """Write the page, or check that it is current."""
    parser = argparse.ArgumentParser(
        description="Make REFERENCE.md from the templates."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="change nothing; fail if REFERENCE.md is out of date",
    )
    args = parser.parse_args()

    page, problems = make_reference()
    if problems:
        print("ERROR: Fix these first:", *problems, sep="\n  ", file=sys.stderr)
        return 1

    if args.check:
        current = REFERENCE.read_text(encoding="utf-8") if REFERENCE.is_file() else ""
        if current != page:
            print(
                "ERROR: REFERENCE.md is out of date. "
                "Run: uv run tools/make_reference.py",
                file=sys.stderr,
            )
            return 1
        print("REFERENCE.md is up to date.")
        return 0

    # REQ: Write UTF-8 with LF line endings on every operating system.
    REFERENCE.write_text(page, encoding="utf-8", newline="\n")
    print("Wrote REFERENCE.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
