"""Houseplant complaint, delivered in a single line.

The fern on the windowsill has kept its own ledger of the week:
two leaves let go, one hint dropped beside them, and a vacuum
that tidied away every signal before anyone read it.
"""

import os
import sys

# The grievance, kept in three beats so the count can land last.
OPENING = ("Still", "thirsty.")
EVIDENCE = ("I", "dropped", "two", "leaves", "and", "one", "hint.")
VERDICT = ("You", "vacuumed", "all", "three.")

# Bounty gate for this one-liner: 1-140 characters, at most 20 words.
CHAR_LIMIT = 140
WORD_LIMIT = 20


def compose_line():
    """Join the three beats into the plant's one-sentence complaint."""
    beats = (" ".join(OPENING), " ".join(EVIDENCE), " ".join(VERDICT))
    return " ".join(beats)


def within_gate(line):
    """True when the line fits the character and word ceilings."""
    words = line.split()
    return 1 <= len(line) <= CHAR_LIMIT and len(words) <= WORD_LIMIT


def emit(line):
    """Send the complaint to stdout and to the harness output file."""
    sys.stdout.write(line + "\n")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass  # stdout already carries the entry; the file is a courtesy copy.


def main():
    line = compose_line()
    if not within_gate(line):
        raise SystemExit("composed line breaches the bounty gate")
    emit(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
