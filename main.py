#!/usr/bin/env python3
"""Write the make.fun bounty entry verbatim to /output/entry.txt.

Standard library only, fully deterministic: the entry is a single string
literal below and is written unchanged (UTF-8, no trailing newline).
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 500
EXPECTED_LINES = 6

ENTRY = """My Dog Ate My Alarm turns lateness into a boss-ready story: the neighbour's sprinkler, the bus that ghosted you, or the cat sitting on your keys.
• Vivid, funny, oddly plausible one-liners
• Matched to your job and your manager's sense of humour
• Remembers past excuses so you never repeat one
• Copy and send in one tap
Download My Dog Ate My Alarm — make lateness a story worth telling."""


def validate(text: str) -> str:
    """Check the entry against the bounty constraints."""
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d chars, exceeds the %d-char limit"
            % (len(text), MAX_CHARS)
        )
    if text.endswith("\n"):
        raise ValueError("entry text must not end with a newline")
    line_count = len(text.split("\n"))
    if line_count != EXPECTED_LINES:
        raise ValueError(
            "entry has %d lines, expected %d" % (line_count, EXPECTED_LINES)
        )
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry to path, creating the directory if needed."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> None:
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
