#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun bounty entry.

Writes one line, the note a neglected houseplant leaves for the
person who forgot to water it, to /output/entry.txt.

Python 3.13 standard library only. No network access.
"""

import os

ENTRY_LINE = (
    "Don't worry about me \u2014 I've only been drooping for a week, "
    "and the soil stopped asking days ago."
)

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only whitespace, and exactly one line.
MAX_CHARS = 200


def check_gate(line: str) -> None:
    """Raise ValueError if the entry line would fail the sealed gate."""
    if not isinstance(line, str):
        raise ValueError("entry line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARS} characters, got {len(line)}"
        )

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    check_gate(ENTRY_LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
