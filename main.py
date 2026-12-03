#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line (1-199 chars, UTF-8) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default: out/).

The line sells a parachute to a penguin: an unexpected product/buyer
pair (not the comb and the bald man retold), played dead straight as a
real offer — the thing named, a price given, a reason to act — with the
laugh landing in the last few words.
"""

import os
import sys
from pathlib import Path

# The sales line. One line, well inside the 199-character cap:
# a real offer (thing named, price given), played dead straight, with
# the joke landing in the last few words and no warm-up or filler.
LINE = "Parachute, only $199 \u2014 penguins can't fly, but they can arrive in style."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    path = Path(out_dir) / "entry.txt"
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        print(f"entry line is {len(text)} chars, outside 1-199", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry line must be a single clean line", file=sys.stderr)
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
