#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

The program holds one fixed sales line and writes it to
``entry.txt`` in the make.fun output directory: ``$MAKEFUN_OUTPUT_DIR``
when set, ``/output`` otherwise. Before writing, the line is checked
against the bounty gate: UTF-8 text, 1 to 199 characters, a single
line, not only whitespace. The write is atomic (temp file + rename)
so a reader never sees a half-written entry.

The pitch itself: a vampire's whole problem with daylight is that the
sunrise is a death sentence. The line sells the sunscreen as the thing
that turns the sunrise from an obituary into a morning — the product
buys back the day, not just the skin.

Pure Python 3 standard library. Deterministic: no clock, no random
numbers, no network, no files read.
"""

import os
import sys

PITCH = (
    "Vampires: one bottle of SPF 50, and the sunrise stops being "
    "your obituary and starts being your morning."
)

LIMIT = 199


def check(line):
    """Return the line if it passes the bounty gate, else raise."""
    if len(line) < 1 or len(line) > LIMIT:
        raise ValueError("line must be 1-%d characters, got %d" % (LIMIT, len(line)))
    if line.strip() == "":
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")
    return line


def main(argv):
    """Validate the pitch; with --check, stop there without writing."""
    line = check(PITCH)
    if "--check" in argv[1:]:
        print("pitch OK: %d characters, single line" % len(line))
        print(line)
        return 0
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    staging = target + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    os.replace(staging, target)
    print("%d characters -> %s" % (len(line), target))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
