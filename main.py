#!/usr/bin/env python3
"""Quantum One-Liner: The Joke Contest.

Writes a single one-line joke about quantum computers to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only.
"""

import os

JOKE = "My quantum laptop runs every app at once \u2014 shame the battery only lasts until you check it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
