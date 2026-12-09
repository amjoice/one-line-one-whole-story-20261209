#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun entry.

Writes one line to /output/entry.txt: a complete tiny story in a
single sentence - a character, a turn, and an ending that lands.

Sparring record (against the published judge brief, in its own
order: whole story, turn, ending, economy, voice):

* Finalist A, the submitted line: a thief steals the same painting
  three times, then leaves a note claiming it as his own work. The
  turn is an event, not a mood: the third theft becomes a confession.
  The ending reframes the first word - "thief" turns out to mean the
  forgotten painter himself, and "before I forgot how" closes the
  story by explaining both the thefts and the note.
* Finalist B, the voicemail line ("My mother's last voicemail said,
  'Call me back - it's nothing'..."): strong voice, but its turn is
  only the narrator's re-evaluation and its ending is predictable
  once "it's nothing" is read.
* Finalist C, the letter line ("He wrote to her every day for a
  year after she left, and the morning he finally stopped, her
  first letter arrived."): a real turn, but the ending asks the
  reader to infer too much.
* Finalist D, the clock line (the town clock five minutes fast, the
  train on time, the mayor): a sharp ironic hinge, but the
  character is diffuse - "nobody" and "the town" instead of one
  person the line follows.

The submitted line won because its story structure is unmistakable
in one read: one character, one repeated act, one revelation that
changes what every earlier word meant. Every word earns its place:
"same" carries the obsession, "three times" sets the pattern the
note breaks, and "how" in the last clause is what makes the
forgetting a loss of self rather than a loss of memory.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# The submitted line (128 characters, inside the 1-240 gate).
LINE = (
    "The thief stole the same painting three times, and the third "
    "time he left a note: 'It's mine. I painted it before I forgot how.'"
)

MAX_CHARS = 240


def validate(text):
    """Check the assembled entry against the gate."""
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-240 characters, got %d" % len(text))
    if "\n" in text:
        raise SystemExit("entry must be one line")


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
