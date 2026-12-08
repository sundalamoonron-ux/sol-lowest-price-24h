"""Prediction: Solana's lowest price in the next 24 hours.

One line: a single predicted lowest SOL price in USD for the next 24
hours, plus a few words on why. The call is built from the live market
read at build time (8 Dec 2026 ~22:25 WITA / 14:25 UTC, CoinGecko):
SOL $59.74, 24h range $58.72-$62.13, down 1.98% on the day.

The call: $57.20. It breaks today's $58.72 low, so it is a real,
checkable position a trader can act on, not a hedge near the current
price. The reason points at concrete levels: the day's low at $58.72
and sellers pressing the $59 floor while the slide extends.
"""

import os

# --- The call (live market read, 8 Dec 2026 ~22:25 WITA) ---
PRICE_NOW = 59.74        # SOL USD at build time (CoinGecko)
LOW_24H = 58.72          # today's low so far
HIGH_24H = 62.13         # today's high so far
CHANGE_24H_PCT = -1.98   # down on the day

PREDICTED_LOW = 57.20    # breaks today's $58.72 low; -4.2% from $59.74
REASON = (
    "breaks today's $58.72 low as the -2% slide extends through "
    "the Asia session, sellers pressing the $59 floor"
)

ENTRY = f"${PREDICTED_LOW:.2f} \u2014 {REASON}"


def validate(text):
    """Gate: /output/entry.txt must be 1-180 chars of UTF-8 text, one line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 180:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-180")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    print(f"({len(entry)} chars)")


if __name__ == "__main__":
    main()
