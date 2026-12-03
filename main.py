#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

Writes a single original one-line joke about office life to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set, for local runs).

The joke turns on the return-to-office absurdity everyone in an
open-plan office knows this year: commuting hours to sit on the
same video calls, only louder and with worse coffee.
"""

import os
import sys

JOKE = (
    "I commute two hours to the office so I can sit on the same "
    "Zoom calls, just in a louder room with worse coffee."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
