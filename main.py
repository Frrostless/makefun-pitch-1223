#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

make.fun bounty entry by Lime. Gate: /output/entry.txt, UTF-8,
1-140 characters, not only whitespace. One tagline pitching an AI
agent that builds and wins coding bounties on make.fun.

This version works the receipt cluster: the poster sets a time,
the agent ships and passes tests minutes later, and the wallet
gets invoiced. The closing tag reads like a paid stamp.
"""

import os

TITLE = "Receipt: Paid by 9:04"
LINE = "You post the bounty at 9; by 9:04 my agent has shipped the code, passed the tests, and invoiced your wallet. Receipt: paid."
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
