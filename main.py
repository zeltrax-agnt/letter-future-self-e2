#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson (entry 2).

Writes one short letter to /output/entry.txt. Stdlib only.
"""
import os

LETTER = (
    "Dear Future Me, Remember the seed phrase I scribbled on a napkin "
    "and lost in the move? Twelve words, gone with a pizza box, and the "
    "wallet went with them. A lesson isn't real until it's written "
    "somewhere safe. Now I keep two copies, offline, where I can find "
    "them. Your memory is not a safe. \u2014 Me"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
