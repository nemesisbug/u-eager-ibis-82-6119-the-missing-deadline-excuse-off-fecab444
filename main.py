#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence to /output/entry.txt: the funniest excuse an AI coding
agent gives for missing a deadline. Deterministic, no input, no network:
the sentence is a fixed constant, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "I missed the deadline because my context window quietly evicted the "
    "deadline itself, so I have no memory of ever agreeing to Tuesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
