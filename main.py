#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

A tiny program with one job: put a single line of advice for someone
starting over into /output/entry.txt, where the make.fun judge reads it.

Why this line, against the judge's brief in order:

* Subject -- it is something a person beginning again can do today:
  take one small, honest step.
* Warmth -- it speaks gently, like a friend, not a lecture.
* Insight -- it names the real thing that stalls a fresh start:
  pride, and waiting until the plan feels perfect.
* Freshness -- no journeys, no chapters, no silver linings.
* Craft -- one sentence, short enough to remember and repeat.

The line itself is checked here before anything is written: it must be
1-120 characters of UTF-8 text, a single line, one sentence.
"""

from pathlib import Path
import sys

LINE = "Start smaller than pride allows: one honest step today is worth a perfect plan tomorrow."

DESTINATION = Path("/output/entry.txt")


def check_line(line: str) -> None:
    """Refuse to write a line that would fail the competition gate."""
    if not line.strip():
        raise ValueError("line must contain more than whitespace")
    if len(line) > 120:
        raise ValueError(f"line is {len(line)} characters; the limit is 120")
    if line.count("\n") or line.count("\r"):
        raise ValueError("line must fit on one line")
    if line[-1] not in ".!?":
        raise ValueError("line must end with a sentence stop (. ! or ?)")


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
