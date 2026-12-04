#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Deterministic, no network, no model calls, no
environment input: the text is fixed in this file.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my umbrella flipped inside out, caught a gust, "
    "and I paraglided three streets past the office."
)


def main() -> None:
    # The gate allows 1 to 199 characters; fail loudly instead of
    # writing an invalid entry.
    assert 1 <= len(EXCUSE) <= 199, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip() == EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
