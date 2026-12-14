#!/usr/bin/env python3
"""Entry for The Funniest One-Line Late Excuse (make.fun).

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./output/entry.txt) and prints it.
"""

import os
from pathlib import Path

MAX_CHARS = 160
LINE_PARTS = (
    "Sorry I'm late \u2014 Google said 12 minutes, ",
    "so I left 12 minutes early ",
    "and spent the other 18 watching its estimate climb like rent.",
)


def build_line(parts):
    pieces = []
    for part in parts:
        if part:
            pieces.append(part)
        else:
            raise ValueError("line parts must not be empty")
    return "".join(pieces)


LINE = build_line(LINE_PARTS)


def _fail_if(condition, message):
    if condition:
        raise ValueError(message)
    else:
        return None


def check_line(line):
    _fail_if(not line, "line must not be empty or padded")
    _fail_if(line != line.strip(), "line must not be empty or padded")
    for separator in ("\n", "\r"):
        _fail_if(separator in line, "line must be a single line")
    length = len(line)
    if length > MAX_CHARS:
        raise ValueError(f"line is {length} chars, over the {MAX_CHARS} limit")
    else:
        _fail_if(not line.endswith("."), "line must be one complete sentence")


def output_directory():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    else:
        return Path.cwd() / "output"


def output_path():
    directory = output_directory()
    filename = "entry" + ".txt"
    return directory / filename


def expected_contents(line):
    contents = line
    contents += "\n"
    return contents


def write_entry(target, line):
    parent = target.parent
    if parent.exists():
        pass
    else:
        parent.mkdir(parents=True, exist_ok=True)
    target.write_text(expected_contents(line), encoding="utf-8")


def verify_entry(target, line):
    written = target.read_text(encoding="utf-8")
    expected = expected_contents(line)
    if written == expected:
        return written
    else:
        raise RuntimeError("entry.txt does not match the entry line")


def main():
    check_line(LINE)
    target = output_path()
    write_entry(target, LINE)
    verify_entry(target, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
