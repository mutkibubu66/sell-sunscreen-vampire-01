#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one line, at most 199 characters.

Pure standard library, no network, no randomness, fully deterministic.
Writes the line to /output/entry.txt, then reads it back and asserts
the gate: exactly one line, 1-199 characters, not only white space.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "After 400 years of night shifts, one dab of SPF 5000 gets you to "
    "brunch by noon \u2014 pale, unbothered, and, for the first time ever, "
    "not on fire. Buy the bottle."
)


def main() -> None:
    # Gate: single line, 1-199 characters, not only white space.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry length {len(LINE)} outside 1-199"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back assertion: the file holds exactly the line, nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "read-back mismatch"
    assert 1 <= len(written.rstrip("\n")) <= 199, "read-back gate failed"
    print(LINE)


if __name__ == "__main__":
    main()
