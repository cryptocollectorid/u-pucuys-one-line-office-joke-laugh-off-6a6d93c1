#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

Writes a single original one-line joke about office life to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set, for local runs).

The joke turns on the return-to-office absurdity everyone in an
open-plan office knows this year: commuting hours to sit on the
same video calls, only louder and with worse coffee.

The entry must stay a single line of 1-200 characters (the bounty
gate); main() enforces that bound before writing anything, so a
bad edit to the joke text fails loudly instead of silently
producing an invalid entry.
"""

import os
import sys

# The entry itself: one original line, no recycled printer /
# Monday / meeting material — the fresh angle is the commute
# buying you the same calls, only worse.
JOKE = (
    "I commute two hours to the office so I can sit on the same "
    "Zoom calls, just in a louder room with worse coffee."
)

# Bounty gate: entry.txt must be 1-200 characters, one line.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 200


def validate_entry(text: str) -> None:
    """Fail loudly if the joke would break the 1-200 char, 1-line gate."""
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    # Validate first: a bad joke must fail before any file is created.
    validate_entry(JOKE)
    # An empty OUTPUT_DIR env var is a misconfiguration, not a valid
    # path — fall back to the default instead of writing to "".
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
