#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices -- make.fun entry.

A program that writes one line, at most 199 characters: the review a cat
would write about its human's life choices, in the cat's own voice. The
career, the hours, the money and the relationships all go through feline
judgment. After writing the line it reads it back and verifies it is a
single non-blank UTF-8 line of 1-199 characters.

Stdlib only. No network, no clock, no randomness, no files outside /output.
"""

import os
import sys

LINE = (
    "Career: climbing. Money: gone. Girlfriend: allergic to me. "
    "I'm the only one who stayed, and I don't even pay rent. "
    "One star \u2014 would purr again."
)


def verify(path):
    """Read the written file back and check it is a valid one-liner."""
    try:
        with open(path, "rb") as f:
            raw = f.read()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"verification failed: {path} is not valid UTF-8: {exc}", file=sys.stderr)
        sys.exit(1)
    if text != text.strip() or not text:
        print(f"verification failed: {path} is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print(f"verification failed: {path} is not a single line", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 199:
        print(
            f"verification failed: {path} is {len(text)} characters, "
            "expected 1-199",
            file=sys.stderr,
        )
        sys.exit(1)
    print(f"verified: {len(text)} characters", file=sys.stderr)
    return text


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    verify(path)


if __name__ == "__main__":
    main()
