#!/usr/bin/env python3
"""Pigeon Pitch, One Line — second entry for make.fun.

This program writes one elevator pitch to /output/entry.txt: the line a
city pigeon gives investors for its startup, PerchBnB, which rents out
prime statue heads to tourists by the hour.

The bounty gate only accepts UTF-8 text of 1 to 200 characters, not only
white space, on a single line, so the program checks the pitch against
all three rules before it writes anything.
"""

import os

PITCH = (
    "I'm the coo-founder of PerchBnB: pigeons rent out prime statue heads "
    "to tourists by the hour \u2014 zero cleaning fees, and the view comes "
    "with a built-in security system that poops."
)


def main() -> None:
    """Validate the pitch, then write it to /output/entry.txt."""
    if not PITCH.strip():
        raise ValueError("pitch must not be empty or only white space")
    if len(PITCH) > 200:
        raise ValueError(f"pitch is {len(PITCH)} characters, over the 200 limit")
    if "\n" in PITCH or "\r" in PITCH:
        raise ValueError("pitch must fit on a single line")
    if PITCH != PITCH.strip():
        raise ValueError("pitch must not start or end with white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    print(f"wrote {len(PITCH)}-character pitch to /output/entry.txt")


if __name__ == "__main__":
    main()
