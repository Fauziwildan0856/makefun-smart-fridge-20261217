#!/usr/bin/env python3
"""Entry for make.fun bounty: What Your Smart Fridge Judges You For at 2 AM."""

import os
import sys

ENTRY = (
    "2:14 AM, door #4: cheese inspected, leftovers declined, "
    "mustard re-audited. At this rate, your snack search gets "
    "renewed for season two."
)
MAX_CHARS = 180


def main() -> int:
    # Fall back to /output when the variable is unset or set-but-empty.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert len(written) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    print(f"Wrote {len(written)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
