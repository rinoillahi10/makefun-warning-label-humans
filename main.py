#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt:
a single line of plain text, at most 25 words, funny and painfully accurate.

Deterministic: the same label bytes are written on every run. No network,
no randomness, no input files.
"""

import os

# The label: one line, plain text. Every word earns its place.
# "WARNING" gives it the printed-label voice; the first sentence names what
# a human runs on; the second names the behaviour everyone recognises.
# Verified: 14 words, 100 characters (without the trailing newline),
# one line — inside the 25-word / 180-character limits.
LABEL = (
    "WARNING: Contents need sleep, food, and validation. "
    "Will ignore instructions, then blame the manual."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
