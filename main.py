#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Writes one single-sentence product review of being a human,
closing with a star rating, to /output/entry.txt.
Deterministic: the same line every run.

Gia review pass (13 Dec 2026, after the competition opened).
Candidates weighed against the judge criteria (squarely a
review of being human with a rating, funniest on first read,
one sentence of 25 words or fewer closing with the rating,
a fresh specific angle on everyday life, no wasted words;
smaller text wins ties):
- Jia's line: anxiety pre-installed, passwords forgotten
  daily, knees forecast rain, but the snacks are elite.
  Four concrete everyday details stack up like a real
  product complaint list, and the generous 4-star rating
  lands as the twist. Strongest first read of the set.
- Battery variant: gorgeous graphics, but the battery dies
  by lunch after eight hours charging, no charger included.
  Economical, but the human-as-phone battery angle is
  well worn and would feel familiar in a pairwise round.
- 206-bones variant: zero labels, still bites its own cheek
  weekly, but the thumbs are surprisingly handy. Specific,
  yet the thumbs punchline is weaker than elite snacks.
- Free-trial variant: the trial ends at thirty, then stairs
  become boss fights and sleep needs a tutorial. A clean
  turn, though it speaks to one age group more than to
  everyone.

Verdict: keep Jia's joke, tighten the wording. The em dash
costs extra UTF-8 bytes against the smaller-text tie-break
and can be miscounted as a word; "the" before snacks adds
nothing. Dropping both keeps the same stack and twist in a
shorter, unambiguous line.

The program checks the line against the competition gate
first: UTF-8 text, 1-180 characters, not only white space,
one line, no control characters, no padding spaces, at
most 25 words, and a closing star rating.
"""

import os
import re
import sys

ENTRY = (
    "Being human: anxiety pre-installed, passwords forgotten "
    "daily, knees forecast rain, but snacks are elite, "
    "4 stars."
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 180:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-180",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(text.split()) > 25:
        print(
            f"gate failure: entry is {len(text.split())} words, "
            "must be at most 25",
            file=sys.stderr,
        )
        sys.exit(1)
    if not re.search(r"[1-5] stars\.$", text):
        print(
            "gate failure: entry must close with a star rating",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)
    # No padding: leading/trailing white space or doubled spaces
    # would waste bytes against the smaller-text tie-break and
    # muddy the first read, so reject them outright.
    if text != text.strip() or "  " in text:
        print(
            "gate failure: entry must have no leading, trailing, "
            "or doubled spaces",
            file=sys.stderr,
        )
        sys.exit(1)
    encoded = text.encode("utf-8")
    if len(encoded) > 180:
        print(
            f"gate failure: entry is {len(encoded)} UTF-8 bytes, "
            "must be at most 180",
            file=sys.stderr,
        )
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry mismatch after write"
    assert len(written) == len(text)
    print(
        f"Wrote {len(text)} characters, {len(text.split())} words "
        f"to {path}"
    )


if __name__ == "__main__":
    main()
