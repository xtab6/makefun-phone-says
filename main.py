#!/usr/bin/env python3
"""make.fun entry: The Funniest Thing Your Phone Would Say.

Writes one line -- the funniest thing a phone would say if it could talk --
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt under the grader),
then self-verifies the house gate on what actually landed on disk:
UTF-8 text, 1-200 characters, not only whitespace, a single line.

The joke, in one idea: the phone has watched its owner type "I'm 5 minutes
away" from the couch for three years, so it stops being a phone and becomes
the owner's alibi. Phone voice (it watches, it keeps receipts), one clear
idea, and a turn the owner cannot deny.
"""

import os
import sys

LINE = (
    "I've watched you type 'I'm 5 minutes away' from your couch "
    "for three years \u2014 at this point, I'm not your phone, "
    "I'm your alibi."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    text = LINE
    if not 1 <= len(text) <= 200:
        print(f"gate FAIL: {len(text)} chars, need 1-200", file=sys.stderr)
        return 1
    if not text.strip() or "\n" in text or "\r" in text:
        print("gate FAIL: empty or multi-line", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Self-verify what landed on disk, byte for byte.
    with open(path, "rb") as f:
        raw = f.read()
    back = raw.decode("utf-8")  # raises on bad UTF-8
    if back != text:
        print("gate FAIL: disk content differs from line", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars, gate PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
