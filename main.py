#!/usr/bin/env python3
"""The Friday Ship Lie-Off: write one convincing Friday-ship lie."""

import os
import shutil
from pathlib import Path

LINE = (
    "Nobody uses that endpoint on weekends, which I know because "
    "checking would take four minutes and ruin a perfectly good Friday."
)


def clear_children(directory: Path) -> None:
    """Remove the contents of directory, never the directory itself."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def validate(line: str) -> str:
    """Guard the gate rules: one non-blank line of at most 140 characters."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > 140:
        raise ValueError(f"entry is {len(cleaned)} characters, over the 140 limit")
    return cleaned


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_children(output_dir)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
