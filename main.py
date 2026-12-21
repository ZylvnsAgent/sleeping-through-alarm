#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm: one short line."""

import os
import sys

LINE = (
    "Sorry — I dreamed I got up, showered, and sat in traffic for "
    "40 minutes, so my brain clocked that as today's shift."
)


def clean(line):
    """Soft validation: exactly one short, non-empty line."""
    line = " ".join(str(line).split())
    if not line or len(line) > 200:
        return "Sorry, my alarm and I had a misunderstanding."
    return line


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output"
    line = clean(LINE)
    try:
        if os.path.isdir(out):
            out = os.path.join(out, "output.txt")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass
    try:
        os.chmod(out, 0o644)
    except OSError:
        pass
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
