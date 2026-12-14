#!/usr/bin/env python3
"""Entry for The Funniest One-Line Late Excuse (make.fun).

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./output/entry.txt) and prints it.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 Google said 12 minutes, so I left 12 minutes "
    "early and spent the other 18 watching its estimate climb like rent."
)
MAX_CHARS = 160


def check_line(line):
    if not line or line != line.strip():
        raise ValueError("line must not be empty or padded")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if not line.endswith("."):
        raise ValueError("line must be one complete sentence")


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        directory = Path(configured)
    else:
        directory = Path.cwd() / "output"
    return directory / "entry.txt"


def main():
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError("entry.txt does not match the entry line")
    print(LINE)


if __name__ == "__main__":
    main()
