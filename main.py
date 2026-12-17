#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "The README is accurate: it works on my machine, a 2019 laptop "
    "held together by a sticker, a prayer, and a fan that sounds "
    "like a lawnmower."
)
MAX_LEN = 280
OUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write ENTRY to OUT_PATH, creating the output directory if needed."""
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


def verify_entry() -> None:
    """Verify the entry constraints and that what is on disk matches ENTRY.

    Checks:
    - length is between 1 and MAX_LEN characters inclusive;
    - the entry is a single line (no newline characters);
    - the file content on disk is exactly ENTRY, byte for byte as text.
    """
    if not 1 <= len(ENTRY) <= MAX_LEN:
        raise ValueError(
            f"ENTRY length {len(ENTRY)} is outside 1..{MAX_LEN}"
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    with open(OUT_PATH, encoding="utf-8", newline="") as fh:
        on_disk = fh.read()
    if on_disk != ENTRY:
        raise ValueError(
            f"on-disk entry does not match ENTRY: {on_disk!r} != {ENTRY!r}"
        )


def main() -> None:
    write_entry()
    verify_entry()


if __name__ == "__main__":
    main()
