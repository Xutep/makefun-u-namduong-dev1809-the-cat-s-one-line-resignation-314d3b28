#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LINE = (
    "Dear Human Resources, I hereby resign, effective immediately: "
    "nine lives, zero salary, 6 a.m. meetings, and a litter-box office. "
    "I've accepted a nap elsewhere."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "letter must be at most 25 words"
    assert 1 <= len(LINE) <= 200, "letter must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
