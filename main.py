#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. Deterministic: no input, no randomness, no network.
"""
import os

ENTRY = (
    "No rush at all \u2014 my leaves have only been drooping since Tuesday, "
    "and I do so admire your consistency."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
