#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes the final one-line excuse to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "I read your 02:14 essay about the dishes twice, cried once, then my "
    "phone died mid-sentence, leaving 'k' as my last will."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
