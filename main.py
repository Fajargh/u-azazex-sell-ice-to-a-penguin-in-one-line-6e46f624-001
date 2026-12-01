#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line -- make.fun entry.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
The line is deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = (
    "For the price of one waddle, this hand-chipped cube from a "
    "10,000-year-old glacier turns your igloo into Antarctica's only "
    "five-star cocktail bar -- and your neighbors will queue for a taste."
)

MAX_CHARS = 199


def main() -> None:
    # The sealed gate only accepts 1..199 characters of non-whitespace text.
    length = len(ENTRY)
    if not 1 <= length <= MAX_CHARS:
        raise SystemExit(f"entry is {length} chars, must be 1..{MAX_CHARS}")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
