#!/usr/bin/env python3
"""Write the one-line late excuse entry to entry.txt.

Angle: not oversleeping, not traffic — a heroic detour. The narrator
stopped to help, the help escalated absurdly, and the last beat reverses
who was actually in charge of the situation.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: I helped a grandma cross the street, she made me "
    "cross back to prove she didn't need help, and by lap three we'd "
    "picked up a small parade."
)

MAX_CHARS = 160


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry too long: {len(ENTRY)} > {MAX_CHARS} chars", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
