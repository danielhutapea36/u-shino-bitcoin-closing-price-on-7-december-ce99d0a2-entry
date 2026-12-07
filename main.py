"""Write the entry for make.fun's "Bitcoin Closing Price on 7 December".

The program emits exactly two things, as the competition's brief
requires: one exact Bitcoin price in USD for the Binance BTC/USDT
daily close on 7 December 2026, and one sentence of concrete reasoning
naming the level, flow and catalyst behind that number. The price is
the 38.2% Fibonacci retracement of the slide from the 1 December close
to the 5 December low, so the number follows from the mechanism the
sentence names. It validates the text against the competition's gate
before writing it, then reads the file back and confirms it holds
exactly that text and nothing else.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt)
"""

import os
import re
import sys

PRICE_RE = re.compile(r"\$\d[\d,]*(\.\d+)?")

ENTRY = (
    "$48,039. Bitcoin reclaims the 38.2% Fibonacci retracement of its "
    "$59,696 to $40,833 slide after $1.25bn left US spot ETFs in two "
    "sessions, with the 25bp Fed hike on 9 December already priced in."
)

MAX_CHARS = 240


def problems(text):
    """Return a list of gate failures for `text`; empty means it passes."""
    found = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < 1:
        found.append("entry is empty")
    if len(text) > MAX_CHARS:
        found.append("entry is %d characters, over the %d limit"
                     % (len(text), MAX_CHARS))
    if not text.strip():
        found.append("entry is only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        found.append("entry holds a control character")
    if "\n" in text or "\r" in text:
        found.append("entry is not a single line")
    if not any(ch.isalpha() for ch in text):
        found.append("entry holds no letter")
    if not PRICE_RE.search(text):
        found.append("entry holds no exact price call")
    return found


def emit(text):
    """Write `text` to entry.txt and read it back; 0 on success, 1 on failure."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(target, "rb") as handle:
        raw = handle.read()
    if raw != text.encode("utf-8"):
        print("read-back mismatch: file does not hold the entry",
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters, %d words)"
          % (target, len(text), len(text.split())))
    return 0


def main():
    faults = problems(ENTRY)
    if faults:
        for fault in faults:
            print("gate rejected: " + fault, file=sys.stderr)
        return 1

    return emit(ENTRY)


if __name__ == "__main__":
    sys.exit(main())
