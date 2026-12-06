#!/usr/bin/env python3
"""Write the vibe-check bounty entry to /output/entry.txt (or MAKEFUN_OUTPUT)."""

from __future__ import annotations

import os
from pathlib import Path
import sys
import unicodedata

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 199

ENTRY = (
    "This codebase gives off velvet-rope minimalism: an MIT license, "
    "three trophy badges, and a crypto wallet stand guard over one "
    "Python script whose entire job is writing this sentence."
)


def validate_entry(text: str) -> None:
    """Validate a non-blank single line of 1-199 code points without control chars."""
    if not text or not text.strip():
        raise ValueError("Entry must not be blank.")
    if "\n" in text or "\r" in text or text.splitlines() != [text]:
        raise ValueError("Entry must be exactly one line with no line breaks.")
    for index, ch in enumerate(text):
        if unicodedata.category(ch) == "Cc":
            raise ValueError(
                f"Entry must not contain control characters (found U+{ord(ch):04X} at index {index})."
            )
    length = len(text)
    if not (1 <= length <= MAX_LENGTH):
        raise ValueError(
            f"Entry must be between 1 and {MAX_LENGTH} code points, got {length}."
        )


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        return 1

    output_path = Path(
        os.environ.get("MAKEFUN_OUTPUT", "").strip() or DEFAULT_OUTPUT_PATH
    )
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(ENTRY.encode("utf-8"))
    except OSError as exc:
        print(f"Failed to write entry to {output_path}: {exc}", file=sys.stderr)
        return 1

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
