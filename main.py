#!/usr/bin/env python3
"""One Line, One Whole Story — entrypoint.

Writes a single story line to /output/entry.txt.
Stdlib only, deterministic, no network, no Pillow.
"""

import os

OUT_DIR = "/output"
OUT_NAME = "entry.txt"

STORY_LINE = (
    "The thief stole the same painting three times, "
    "and the third time he left a note: "
    "'It's mine. I painted it before I forgot how.'"
)


def output_path():
    """Build the output file path from its parts."""
    return os.path.join(OUT_DIR, OUT_NAME)


def write_story(path, line):
    """Write the story line as a single line to path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return len(line)


def main():
    path = output_path()
    chars = write_story(path, STORY_LINE)
    print("Wrote %s (%d chars)" % (path, chars))


if __name__ == "__main__":
    main()
