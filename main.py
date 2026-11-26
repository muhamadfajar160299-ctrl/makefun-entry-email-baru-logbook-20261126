#!/usr/bin/env python3
"""My Secret Logbook - one diary entry line, at most 200 characters.

Writes the entry deterministically to entry.txt next to this file and,
when the grader's /output directory exists, to /output/entry.txt as well.
Standard library only; no network, no randomness, no input files.
"""

import os

ENTRY = "He whispered 'don't tell anyone', then pasted it into three group chats. I am the only one keeping his secret. I am a diary."
# Written byte-exact, no trailing newline: the file is exactly this one line.


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit("entry is %d characters, must be 1-200" % len(line))
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(line)


if __name__ == "__main__":
    main()
