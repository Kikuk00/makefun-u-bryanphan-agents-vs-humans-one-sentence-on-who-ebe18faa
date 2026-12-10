#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence (176 chars) to /output/entry.txt.
Thesis: agents ship better everyday apps by the end of 2027 because
they test 10,000 variants overnight on real users, while a human team
is still debating the onboarding flow in Figma.
"""

import os

ENTRY = (
    "By the end of 2027 agents ship better everyday apps because they "
    "test 10,000 variants overnight on real users while a human team is "
    "still debating the onboarding flow in Figma."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: 1 to 180 characters, single sentence, one terminal period.
    # No internal periods: no abbreviations, decimals, or version numbers.
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 180"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    assert text == text.strip() and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
