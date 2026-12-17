#!/usr/bin/env python3
"""A pillow's midnight text to the person who faked sleep on it.

The joke is built in three beats inside one arc. First the accusation
only a pillow can make: it felt the held breath, so the fake sleep was
never convincing from underneath. Then the hyper-specific scene that
proves it -- nine minutes of wedding seating-chart story, endured
motionless. Finally the betrayal flips the expected threat: the pillow
is not going to tell her, it already did, and the last three words are
the confession. The pillow is not a passive prop; it is the witness
who picked a side.

Before writing, the program checks the brief itself: one line, at most
140 characters, ending with a period, with the held breath, the
seating-chart story and the already-told betrayal all present. Any
failure means it refuses to write and exits nonzero.
"""

import os
import sys

TEXT = (
    "You weren't asleep. I felt you hold your breath through her "
    "nine-minute wedding seating-chart story. She already knows. "
    "I told her."
)

LIMIT = 140


def faults_in(text):
    """Every way the line breaks the brief; an empty list means fit."""
    faults = []
    if not text.strip():
        faults.append("the line is empty")
    if len(text) > LIMIT:
        faults.append("longer than %d characters" % LIMIT)
    if any(mark in text for mark in ("\n", "\r", "\t")):
        faults.append("the line is not a single line")
    if not text.endswith("."):
        faults.append("the line does not end with a period")
    if "hold your breath" not in text:
        faults.append("the pillow's evidence is missing")
    if "seating-chart" not in text:
        faults.append("the specific scene is missing")
    if not text.endswith("I told her."):
        faults.append("the betrayal sting is missing")
    if text != text.strip() or "  " in text:
        faults.append("stray spacing in the line")
    if any(ord(ch) > 127 for ch in text):
        faults.append("the line is not plain ASCII")
    return faults


def output_path():
    """Where the grader reads, honoring the output-dir override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    faults = faults_in(TEXT)
    if faults:
        for fault in faults:
            print("refusing to write: " + fault, file=sys.stderr)
        return 1
    destination = output_path()
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
