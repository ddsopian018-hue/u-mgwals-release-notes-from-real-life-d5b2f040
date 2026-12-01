#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output).
Pure stdlib; no network, no fonts, no absolute paths.
"""

import os
import sys

# Technique: flat changelog voice with a version number and an invented
# bug ID; concrete timestamps (03:12 -> 02:47) make the habit specific
# enough to fit no other entry, and the punch lands last as a two-word
# "Won't fix" — the joke is never explained, the user is the bug.
LINE = (
    "v2.0.1 \u2014 'Just one more episode' loop patched: "
    "bedtime improved from 03:12 to 02:47. "
    "Root cause: the user. Won't fix. (BUG-2214)"
)


def main() -> int:
    if not (1 <= len(LINE) <= 160):
        print(f"entry is {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
