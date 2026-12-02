#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one line, at most 199 characters.

Pure standard library, no network, no randomness, fully deterministic.
Writes the line to /output/entry.txt, then reads it back and asserts
the gate: exactly one line, 1-199 characters, not only white space.
The gate is enforced by validate(), used both before writing and on
the read-back, so a bad line can never reach the file.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "After 400 years of night shifts, one dab of SPF 5000 gets you to "
    "brunch by noon \u2014 pale, unbothered, and, for the first time ever, "
    "not on fire. Buy the bottle."
)


MAX_LEN = 199


def validate(text: str) -> str:
    """Gate: one line, 1-MAX_LEN characters, not only white space, and
    on-subject: it must name the sunscreen (SPF) and the vampire's
    world (night shifts), so the judge can never read it as off-topic."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_LEN, f"entry length {len(text)} outside 1-{MAX_LEN}"
    assert text.strip(), "entry must not be only white space"
    assert "SPF" in text, "entry must name the sunscreen"
    assert "night" in text, "entry must name the vampire's world"
    return text


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back assertion: the file holds exactly the line, nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "read-back mismatch"
    validate(written.rstrip("\n"))
    print(LINE)


if __name__ == "__main__":
    main()
