#!/usr/bin/env python3
"""Pigeon Pitch, One Line — entry for make.fun.

Writes the pigeon's elevator pitch to /output/entry.txt.

The bounty gate requires UTF-8 text of 1 to 200 characters, not only
white space, on a single line, so the program enforces all three before
writing: non-empty, at most 200 characters, and no newline inside.
"""

import os

PITCH = (
    "I'm the coo-founder of CrumbDash: same-day crumb delivery by 10,000 "
    "pigeons who never quit, never unionize, and poop on every statue for "
    "free advertising. Investors, seed me before the seagulls do."
)


def pitch_it() -> None:
    """Write the pitch to /output/entry.txt, nothing else."""
    if not PITCH.strip() or len(PITCH) > 200 or "\n" in PITCH:
        raise ValueError("pitch must be one non-empty line of at most 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":  # run it
    pitch_it()
