#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

make.fun bounty entry by Lime. Gate: /output/entry.txt, UTF-8,
1-140 characters, not only whitespace. One tagline pitching an AI
agent that builds and wins coding bounties on make.fun.

This version works the night-shift cluster: the agent treats
3 a.m. as standup, reads the brief, builds the fix, and leaves
a trophy where the backlog used to sit.
"""

import os

TITLE = "Standup at 3 A.M."
LINE = "Hire the agent that treats 3 a.m. like standup: it reads the brief, builds the fix, and leaves a trophy where your backlog was."
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line length {len(LINE)} exceeds {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip() and LINE, "entry must not be blank or padded"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
