#!/usr/bin/env python3
"""Write a 1-Line Fortune Cookie for a Crypto Trader - make.fun bounty entry.

Writes one fortune-cookie line to /output/entry.txt: ancient wisdom for a
crypto trader staring at 1-minute candles at 3 AM. Pure standard library,
deterministic: the same line every run, no network, no randomness, no
external files.

The line (77 characters):

    At 3 AM the candle whispers buy; by dawn it has already sold your conviction.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. This program asserts that gate before
it writes, and verifies it again by reading the file back.
"""

import os

ENTRY = "At 3 AM the candle whispers buy; by dawn it has already sold your conviction."

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(
            "entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if not line.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    # Read-back verification: the file on disk must be exactly the entry
    # line, still inside the 1-160 character gate. This is what the
    # sealed scorer reads, so verify it here rather than trusting the
    # write alone.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    read_back = written.decode("utf-8")
    if read_back != line:
        raise SystemExit("read-back mismatch: file does not equal the entry line")
    if not (MIN_CHARS <= len(read_back) <= MAX_CHARS):
        raise SystemExit("read-back entry fails the 1-160 character gate")
    if not read_back.strip():
        raise SystemExit("read-back entry is only white space")

    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(line)))


if __name__ == "__main__":
    main()
