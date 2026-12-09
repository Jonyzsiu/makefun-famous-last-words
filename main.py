#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent says in the instant before it
breaks production, to /output/entry.txt.
"""

import os

LINE = (
    "I ran the migration on prod because staging was down. "
    "Staging was down because of my last migration."
)


def validate(line: str) -> str:
    """Enforce the sealed gate: 1-140 chars, one line, not only whitespace."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} chars, must be 1-140")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.replace(tmp, "/output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
