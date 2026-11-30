#!/usr/bin/env python3
"""Entrypoint for The Solana One-Liner Open (make.fun).

Writes a single line of copy pitching the Solana network to
/output/entry.txt. The line is fixed and deterministic: every run
produces byte-identical output.

The chosen line names something real the Solana network does well:
money moves around the world in about a second, for less than a cent.
It pitches the network itself - not a coin, a price or a return - in
plain words anyone can repeat to a friend.
"""

import os
from pathlib import Path

# The winning one-liner (106 characters, no trailing newline so the
# file holds exactly the judged text and nothing else).
ENTRY = (
    "Solana moves money around the world in about a second, "
    "for less than a cent \u2014 the internet, but for value."
)

# Grader target. Overridable for local testing via OUTPUT_PATH.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    # Self-check against the competition gate before writing: the
    # file must hold 1-200 characters of UTF-8 text, not only
    # whitespace. Fail loudly here rather than ship an invalid entry.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError(
            f"ENTRY is {len(ENTRY)} characters; gate requires 1-200 "
            "non-whitespace characters"
        )
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, UTF-8, no trailing newline: the gate
    # counts every character in the file (1-200, not only whitespace).
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
