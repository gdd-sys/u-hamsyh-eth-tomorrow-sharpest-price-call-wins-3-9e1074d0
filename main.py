#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a one-day ETH forecast to /output/entry.txt.
Deterministic: no network, no clock, no randomness -- the same bytes
every run, so the two grading runs are byte-identical.
"""

import os

# Forecast for ETH on 2026-12-07 (tomorrow), written 2026-12-06 from
# live market data: ETH ~$1,336, Dec 5 flush to $1,243 (-6%),
# $3.76B liquidations, 14-day RSI 17.8, spot ETF outflows $364.7M
# in the week to Dec 4, support $1,300 / $1,312 pivot, resistance $1,432.
ENTRY = (
    "Call: ETH closes Dec 7 near $1,390 (range $1,360-$1,420): a dead-cat "
    "bounce, not a reversal. Thesis: Dec 5 flush to $1,243 (-6%, $3.76B "
    "liquidations, 14-day RSI 17.8) exhausted forced sellers, and Dec 6 "
    "held $1,300 support and the $1,312 pivot -- oversold mean-reversion "
    "pulls it toward the $1,432 Donchian midpoint. But the trend is still "
    "down: ETH sits ~20% below its 20-day average, spot ETFs bled "
    "$364.7M last week, and the validator exit queue exceeds entries, so "
    "nothing fuels a real rally and $1,432 caps it. Wrong if: close "
    "below $1,300 ($1,243 next) or above $1,510 (June floor reclaimed)."
)

# The gate requires 1-600 characters of non-whitespace UTF-8 text.
assert 1 <= len(ENTRY) <= 600 and ENTRY.strip(), "entry violates the gate"


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
