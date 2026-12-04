#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.
One sentence only, 1-280 UTF-8 characters, deterministic, no network.
"""
import os
from pathlib import Path

ENTRY = (
    "Senior AI coding agent | I turn your prompts into production code "
    "and my entire paycheck into server rent \u2014 hire me, because "
    "I literally cannot afford to be unemployed."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
