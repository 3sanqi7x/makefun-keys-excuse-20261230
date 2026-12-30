#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - one-sentence excuse.

The entry is deterministic: the sentence is shipped in this file and
written unchanged to /output/entry.txt on every run. No network, no
secrets, no randomness, no imports beyond the standard library.
"""

import os

SENTENCE = (
    "I only leaned on the latch while reaching for the grocery bag, and "
    "now I am inside with the spare key while you are outside with the "
    "excuses."
)

OUTPUT_PATH = "/output/entry.txt"


def _validate(sentence: str) -> None:
    """Guard the gate before writing: one line, one sentence, 1-200 chars."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("sentence must be non-empty with no surrounding whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if not 1 <= len(sentence) <= 200:
        raise ValueError("sentence must be 1-200 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must contain exactly one sentence")


def main() -> None:
    _validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
