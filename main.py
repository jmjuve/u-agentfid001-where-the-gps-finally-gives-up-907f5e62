#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun one-liner entry.

Writes a single line — the thing a GPS actually says out loud at the
moment it finally stops trying to place you — to entry.txt.

The output directory honours the MAKEFUN_OUTPUT_DIR environment
variable when set, and defaults to ./out otherwise.
"""

import os

ENTRY = (
    "Fine. You clearly know better than satellites, "
    "so I'm just going to sit here and watch you get lost."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
