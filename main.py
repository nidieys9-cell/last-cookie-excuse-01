#!/usr/bin/env python3
"""Write the one-line excuse for eating the last Christmas cookie.

The contest asks for exactly one funny line of at most 120 characters: the
funniest one-line excuse for eating the last Christmas cookie. The line is
fixed; this program validates it, writes it as UTF-8 with no trailing
newline, then reads the file back and verifies the exact bytes before
reporting success.

Why this wording works: the first half names the last Christmas cookie
outright, so the excuse can never be mistaken for a generic snack joke, and
the mistake itself is a specific visual one -- a flat round cookie taken for
a coaster. The semicolon turns the line on etiquette: by the third bite the
speaker knows exactly what it is and keeps going because stopping would be
rude. Saving "rude" for the final word lets the politeness logic, not the
cookie, carry the punchline.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I mistook the last Christmas cookie for a coaster; "
    "by the third bite, stopping felt rude."
)
MAX_CHARS = 120
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies every contest rule."""
    if not line or not line.strip():
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line contains consecutive spaces")
    for char in line:
        if ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError(f"line contains control character U+{ord(char):04X}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    payload = LINE.encode("utf-8")

    destination = Path(os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)

    written = destination.read_bytes()
    if written != payload:
        print(
            f"error: read-back mismatch at {destination} "
            f"({len(written)} bytes on disk, expected {len(payload)})",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {destination}")
    print(f"line: {LINE}")
    print(f"chars: {len(LINE)} (limit {MAX_CHARS})")
    print(f"bytes: {len(payload)} (UTF-8, no trailing newline)")
    print("verified: read-back matches exactly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
