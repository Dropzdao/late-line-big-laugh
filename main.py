#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun bounty entry.

Writes one line, the funniest excuse for being late to work, to entry.txt.
"""

import os
import sys

ENTRY = "Sorry I'm late — the lift stopped between floors and the only other passenger spent twenty minutes pitching me his startup."

MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 140


def validate_entry(text: str) -> str:
    """Reject entries outside the 1-140 character gate or with line breaks."""
    if not MIN_ENTRY_LEN <= len(text) <= MAX_ENTRY_LEN:
        raise ValueError(
            f"entry must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(text: str) -> None:
    """Write the validated excuse to entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    try:
        entry = validate_entry(ENTRY)
        write_entry(entry)
    except (OSError, ValueError) as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
