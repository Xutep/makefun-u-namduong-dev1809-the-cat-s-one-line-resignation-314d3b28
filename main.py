#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LINE = (
    "Dear Human Resources, I hereby resign, effective immediately: "
    "nine lives, zero salary, 6 a.m. meetings, and a litter-box office. "
    "I've accepted a nap elsewhere."
)


def validate(line: str) -> str:
    """Enforce the gate: one line, at most 25 words, 1-200 characters."""
    if "\n" in line or not line.strip():
        raise ValueError("letter must be a single non-empty line")
    if len(line.split()) > 25:
        raise ValueError("letter must be at most 25 words")
    if not 1 <= len(line) <= 200:
        raise ValueError("letter must be 1-200 characters")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
