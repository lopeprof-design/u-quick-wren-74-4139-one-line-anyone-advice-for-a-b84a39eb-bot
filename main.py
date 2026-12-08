#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

A small program with a single job: write one line of advice for someone
starting over to /output/entry.txt, where the make.fun judge reads it.

The line I chose, and why it fits the judge's brief, in the brief's order:

* Subject -- it is advice a person beginning again can act on the very
  next morning: reserve the first hour of the day for the person they
  want to become, before old habits reclaim it.
* Warmth -- it speaks kindly, like a friend handing over a morning,
  not like a lecture about discipline.
* Insight -- the real enemy of a fresh start is not a lack of plans;
  it is the old life quietly asking for its hours back.
* Freshness -- no journeys, no new chapters, no silver linings.
* Craft -- one sentence, plain words, easy to remember and repeat.

The line is validated here before anything is written: it must be
1-120 characters of UTF-8 text, a single line, one sentence.
"""

import os
from pathlib import Path

LINE = (
    "Give tomorrow's first hour to the person you want to become, "
    "before the old life wakes up and asks for it back."
)

# The grader runs the program with /output provided; ENTRY_OUTPUT_DIR
# exists only so the program can be tested locally without that mount.
OUTPUT_DIR = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
DESTINATION = OUTPUT_DIR / "entry.txt"


def check_line(line: str) -> None:
    """Refuse to write a line that would fail the competition gate."""
    if not line.strip():
        raise ValueError("line must contain more than whitespace")
    if len(line) > 120:
        raise ValueError(f"line is {len(line)} characters; the limit is 120")
    if "\n" in line or "\r" in line:
        raise ValueError("line must fit on one line")
    if line[-1] not in ".!?":
        raise ValueError("line must end with a sentence stop (. ! or ?)")
    # The brief asks for one sentence: a second stop anywhere before the
    # end means the text is two sentences, not one.
    if sum(line.count(stop) for stop in ".!?") != 1:
        raise ValueError("line must be exactly one sentence")


def main() -> int:
    check_line(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE, encoding="utf-8")
    written = DESTINATION.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("what was written does not match the line")
    print(f"Wrote {len(LINE)} characters to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
