#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins (make.fun, $2).

The whole entry is a single sentence that reviews being human the way
a shopper reviews a product: four quick observations, then a rating.

Why this line won the brainstorm in this session:
  - "anxiety pre-installed" frames the mind as factory software nobody
    asked for, which lands in two words.
  - "passwords forgotten daily" is the most universally recognised
    modern-human failure, so it earns its place second.
  - "knees forecast rain" turns ageing into a weather service; the
    body complains before the sky does.
  - "but snacks are elite" is the pivot that keeps the review fond
    instead of bitter, and it sets up the rating.
  - "4 stars" rather than 5 is the final joke: good product, visible
    defects, would still recommend with reservations.

Rivals considered and dropped:
  - A "would not recommend the subscription" angle read as a cliche
    and its 3-star ending felt sour rather than warm.
  - A passwords-plus-knees-only version was clean but carried just two
    gags, so it wasted the 25-word budget.
  - A "ten out of ten for snacks" opener fought with the closing star
    rating and muddied the required format.
  - An "expired warranty on knees" variant was strong, but it lost
    the password gag, which is the most relatable beat.

Competition gates enforced below before anything is written:
  1. The entry is between 1 and 180 characters long.
  2. It is a single line with no leading or trailing padding.
  3. It contains at most 25 whitespace-separated words.
  4. It closes with a star rating such as "4 stars.".

Output contract: write the entry to entry.txt inside the directory
named by the OUTPUT_DIR environment variable, falling back to
/output when that variable is unset, then read the file back and
verify it matches the entry exactly.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "Being human: anxiety pre-installed, passwords forgotten daily, "
    "knees forecast rain, but snacks are elite, 4 stars."
)

MAX_CHARS = 180
MAX_WORDS = 25
RATING_RE = re.compile(r",\s*(\d+)\s+stars?\.$")


def validate(entry):
    """Return a list of gate violations; an empty list means valid."""
    problems = []
    if not 1 <= len(entry) <= MAX_CHARS:
        problems.append(f"length {len(entry)} outside 1-{MAX_CHARS}")
    if entry != entry.strip():
        problems.append("entry has leading or trailing padding")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        problems.append("entry spans more than one line or contains a tab")
    if "  " in entry:
        problems.append("entry contains double-space padding")
    words = entry.split()
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words exceeds the {MAX_WORDS}-word cap")
    rating = RATING_RE.search(entry)
    if not rating:
        problems.append("entry does not close with a star rating")
    elif not 1 <= int(rating.group(1)) <= 5:
        problems.append(f"star rating {rating.group(1)} outside 1-5")
    return problems


def output_path():
    """Resolve entry.txt under OUTPUT_DIR, defaulting to /output."""
    base = os.environ.get("OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")

    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        print("read-back mismatch: file content differs from entry",
              file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
