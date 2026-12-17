#!/usr/bin/env python3
"""Write the one-line entry for the "Works on My Machine" bounty.

The entry is a single line, written as UTF-8 with a trailing newline to
``/output/entry.txt``. Pure standard library, deterministic, no network.
"""

from __future__ import annotations

from pathlib import Path

ENTRY_LINE = "The README is accurate: it works on my machine, a 2019 laptop held together by a sticker, a prayer, and a fan that sounds like a lawnmower."

OUTPUT_PATH = Path("/output") / "entry.txt"
FALLBACK_OUTPUT_PATH = Path("output") / "entry.txt"


def resolve_output_path() -> Path:
    """Prefer /output, but fall back to ./output when it is not writable."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        probe = OUTPUT_PATH.parent / ".write-test"
        probe.touch()
        probe.unlink()
        return OUTPUT_PATH
    except OSError:
        return FALLBACK_OUTPUT_PATH
MIN_LENGTH = 1
MAX_LENGTH = 280


def validate_line(line: str) -> str:
    """Reject empty, multi-line, or out-of-gate entry lines."""
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry line must be {MIN_LENGTH}-{MAX_LENGTH} chars, got {len(line)}"
        )
    return line


def write_entry(path: Path | None = None) -> Path:
    """Write the validated entry line, then read it back to confirm it.

    Falls back to ./output when /output is not writable.
    """
    line = validate_line(ENTRY_LINE)
    target = path if path is not None else resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError(f"verification failed: {target} does not match entry line")
    return target


def main() -> int:
    path = write_entry()
    print(f"Wrote {len(ENTRY_LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
