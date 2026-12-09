#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence (132 characters) to /output/entry.txt:
one real upgrade -- a single egg poached in the broth -- that turns
a packet of instant noodles into a restaurant-grade bowl.

Standard library only. Deterministic: no network, no clock, no
randomness. Running it twice produces byte-identical output.

Honours MAKEFUN_OUTPUT_DIR (and MAKEFUN_INPUT_DIR, accepted but
unused: this entry needs no input) when the kit driver supplies
directories through environment variables.
"""

import os
import sys

ENTRY = (
    "Crack one egg into the broth, poach it until the yolk runs "
    "molten gold, and the packet stops being instant \u2014 it starts "
    "being dinner."
)

MAX_CHARS = 180


def main() -> int:
    text = ENTRY
    if not text or not text.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    if text.count("\n") != 0:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.rstrip().endswith("."):
        print("entry must be one complete sentence", file=sys.stderr)
        return 1
    if "  " in text:
        print("entry has a double space", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
