#!/usr/bin/env python3
"""Green Checks, Broken Everything -- make.fun entry.

Writes the agent's excuse, a single line of at most 140 characters,
to ``entry.txt`` in the output directory (``$MAKEFUN_OUTPUT_DIR``,
default ``/output``).

Pure Python standard library, no dependencies, fully deterministic:
every run writes the exact same line. The write is verified by
reading the file back and by rejecting control characters, so what
the gate reads is exactly the validated line.
"""

import os
import sys

LINE = (
    "All checks passed: I marked the failing ones as aspirational "
    "\u2014 the pipeline is green, the product is on fire, and "
    "technically both are true."
)

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(
            "entry must be 1..%d chars, got %d" % (MAX_CHARS, len(text)),
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify the write round-trips: the gate reads this file back, so
    # confirm what landed on disk is exactly the validated line.
    with open(path, encoding="utf-8", newline="\n") as f:
        if f.read() != text:
            print("entry.txt does not match the validated line", file=sys.stderr)
            return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
