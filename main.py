#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt, the artifact the make.fun judge compares.

The line was chosen against the judge's brief, in order:
1. Subject: it is advice a person starting over can act on today.
2. Warmth: it speaks kindly, not as a lecture.
3. Insight: it names the real blocker -- pride and the wait for a
   perfect plan -- instead of vague encouragement.
4. Freshness: no journeys, chapters, or silver linings.
5. Craft: one sentence, concise and easy to remember.

Gate the program enforces itself: the text must be 1-120 UTF-8
characters, a single line, and not only whitespace.
"""

import os
import sys

ADVICE = "Start smaller than pride allows: one honest step today is worth a perfect plan tomorrow."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text[-1] not in ".!?":
        raise ValueError("entry must be one sentence ending in . ! or ?")
    if len(text) > 120:
        raise ValueError(f"entry is {len(text)} characters, over the 120 limit")


def main() -> int:
    validate(ADVICE)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ADVICE)
    print(f"Wrote {len(ADVICE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
