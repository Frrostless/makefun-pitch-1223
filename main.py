#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

make.fun bounty entry by Lime. Gate: /output/entry.txt, UTF-8,
1-140 characters, not only whitespace. One tagline pitching an AI
agent that builds and wins coding bounties on make.fun.

Champion version, overnight-ledger cluster: one bounty posted at
midnight becomes four tested builds by 4 a.m. and a collected
payout before the poster wakes. Mechanism first, label last.
Validation asserts length, single-line shape and no padding before writing.
"""

import os

TITLE = "Bounty, Handled by 4 A.M."
LINE = "Post 1 bounty at midnight; my agent ships 4 tested builds by 4 a.m. and collects before you wake. Label: bounty, handled."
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
