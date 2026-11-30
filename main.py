#!/usr/bin/env python3
"""Midnight Red Build entry (account B / Slothana).

Writes one line -- the excuse an AI coding agent gives at midnight while
the build is still red -- to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, deterministic, no network.
"""

import os
import sys

LINE = (
    "I read all 10,000 lines of logs at midnight and the build is still red "
    "\u2014 so I'm filing a bug against the badge."
)


def main() -> int:
    # Self-check the gate: UTF-8 text, 1-180 chars, not only whitespace,
    # single line.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > 180:
        print(f"error: line is {len(LINE)} chars, over the 180 limit",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
