#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one bug-report subject line to the entry file. Gate (from the
competition rules): /output/entry.txt must be UTF-8 text of 1 to 200
characters and not only white space. The program validates the line
before and after writing, and fails loudly on any violation instead
of submitting a quietly invalid entry.
"""

import os
import sys
from pathlib import Path

# A concrete consequence (37 rubber ducks), the reporter's own double
# blunder (saved card on the toddler's tablet, taught her the word),
# and the turn saved for the final word: checkout.
ENTRY = (
    "BUG: My toddler ordered 37 rubber ducks since I saved my card "
    "on her tablet and taught her the word checkout."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str, where: str) -> None:
    """Fail hard if the text breaks the gate."""
    if not text.strip():
        raise SystemExit(f"gate violation ({where}): entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit(f"gate violation ({where}): entry must be one line")
    if not text.startswith("BUG: "):
        raise SystemExit(
            f"gate violation ({where}): entry must read as a bug-report "
            "subject line starting with 'BUG: '"
        )
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise SystemExit(
            f"gate violation ({where}): {count} characters, "
            f"allowed {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if not encodable


def output_path() -> Path:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY, "before write")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("gate violation (after write): file content changed")
    validate(written, "after write")
    print(f"wrote {len(written)} characters to {path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
