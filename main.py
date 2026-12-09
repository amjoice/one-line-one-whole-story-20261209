#!/usr/bin/env python3
"""One Line, One Whole Story — entry generator.

Writes a single 128-character story line to /output/entry.txt.
Deterministic, stdlib only, no network, no image libraries.
"""

import os

LINE = (
    "The thief stole the same painting three times, and the third time "
    "he left a note: 'It's mine. I painted it before I forgot how.'"
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print("wrote {} ({} chars)".format(path, len(LINE)))


if __name__ == "__main__":
    main()
