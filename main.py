#!/usr/bin/env python3
"""One-line office joke entry for make.fun.

Writes exactly one line of plain text to /output/entry.txt.
Python standard library only.
"""

import os

JOKE = "My manager called a 'quick sync' in our glass meeting room, and by minute forty the whiteboard had written its own resignation letter."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # One line, no trailing newline: the file is exactly the joke itself.
    # The glass meeting room makes the image specific — everyone in an
    # open-plan office has watched a 'quick' meeting outlive its room.
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
