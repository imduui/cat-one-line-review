#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices -- make.fun entry.

A program that writes one line, at most 199 characters: the review a cat
would write about its human's life choices, in the cat's own voice. The
career, the hours, the money and the relationships all go through feline
judgment.

Stdlib only. No network, no clock, no randomness, no files outside /output.
"""

import os

LINE = (
    "Career: climbing. Money: gone. Girlfriend: allergic to me. "
    "I'm the only one who stayed, and I don't even pay rent. "
    "One star \u2014 would purr again."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
