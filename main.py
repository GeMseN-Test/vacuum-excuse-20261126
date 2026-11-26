#!/usr/bin/env python3
"""Robot vacuum excuse writer.

Reads the one-line excuse from entry.txt (shipped in this repo),
validates it, and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) for the judge.

The line is fixed text written by the author; the program only
validates (UTF-8, 1-140 chars, not only whitespace) and copies it.
Deterministic: same input, same output, every run.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    if not (1 <= len(text) <= 140):
        print(f"entry must be 1-140 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
