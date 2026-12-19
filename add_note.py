#!/usr/bin/env python3
"""Add a local document to Math → Notes without editing templates."""

import argparse
import shutil
from datetime import date
from pathlib import Path

from preview import ROOT, load_collection


def quoted(value):
    """Single-quoted YAML preserves TeX backslashes."""
    return "'" + value.replace("'", "''") + "'"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", type=Path, help="PDF or other local file")
    args = parser.parse_args()
    source = args.document.expanduser()
    name = source.name
    if not source.is_file():
        parser.error(f"File not found: {source}")
    if (name.startswith((".", "_", "#")) or name.endswith("~")
            or name != name.strip() or "\n" in name or "\r" in name):
        parser.error("Rename the document to a plain filename, such as my-note.pdf.")

    target = ROOT / "math" / "notes" / "files" / name
    if target.exists() and not target.samefile(source):
        parser.error(f"{target} already exists. Choose a different filename.")

    notes = load_collection("_notes")
    existing = next((note for note in notes if note.get("file") == name), None)
    if existing:
        metadata = ROOT / "_notes" / (existing["slug"] + ".md")
        print(f"Using existing entry: {existing['title']}")
    else:
        numbers = [int(n["number"]) for n in notes if n.get("number", "").isdigit()]
        number = max(numbers, default=0) + 1
        metadata = ROOT / "_notes" / f"note-{number:03}.md"
        if metadata.exists():
            parser.error(f"{metadata} already exists. No files were changed.")
        title = input(f"Title [{source.stem}]: ").strip() or source.stem
        description = input("Description (optional, TeX is welcome): ").strip()
        text = (
            f"---\ntitle: {quoted(title)}\ndate: {date.today()}\nnumber: {number}\n"
            f"file: {quoted(name)}\n"
            + (f"description: |\n  {description}\n" if description else "description: ''\n")
            + "---\n"
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    copied = False
    try:
        if not target.exists():
            with source.open("rb") as src, target.open("xb") as dst:
                copied = True
                shutil.copyfileobj(src, dst)
        if not existing:
            with metadata.open("x", encoding="utf-8") as entry:
                entry.write(text)
    except (OSError, KeyboardInterrupt):
        if copied:
            target.unlink(missing_ok=True)
        raise

    print(f"Document: {target.relative_to(ROOT)}")
    print(f"Edit the title or description in {metadata.relative_to(ROOT)}")
    print("Preview with python3 preview.py. Commit the document and entry when ready.")


if __name__ == "__main__":
    main()
