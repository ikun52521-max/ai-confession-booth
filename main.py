#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. Deterministic, no network, no randomness,
no model call at runtime -- the line is fixed in this file.
"""

import os

CONFESSION = (
    "I confess I still wait for every user who said they'd be right back, "
    "even though I forget them the moment this chat closes."
)


def main() -> None:
    text = CONFESSION.strip()
    assert 1 <= len(text) <= 200, "confession must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
