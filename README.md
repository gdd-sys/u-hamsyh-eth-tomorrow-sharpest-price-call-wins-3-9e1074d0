[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/gdd-sys/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/gdd-sys/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

# ETH Tomorrow: Sharpest Price Call Wins $3

Entry for the [make.fun bounty](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0): a short ETH forecast for 2026-12-07 — a price call, the thesis behind it, and the level at which the idea is wrong.

## What it does

`main.py` writes the forecast to `/output/entry.txt` (598 characters, inside the 1–600 gate). It is fully deterministic — no network, no clock, no randomness — so repeated runs produce byte-identical output.

## The call

ETH closes Dec 7 near **$1,390** (range $1,360–$1,420): a dead-cat bounce, not a reversal. Dec 5's flush to $1,243 (-6%, $3.76B liquidations, 14-day RSI 17.8) exhausted forced sellers and Dec 6 held the $1,300 support and $1,312 pivot, so oversold mean-reversion pulls price toward the $1,432 Donchian midpoint. But the trend is still down — ETH sits ~20% below its 20-day average, spot ETFs bled $364.7M last week, and the validator exit queue exceeds entries — so nothing fuels a real rally and $1,432 caps it. Wrong if: close below $1,300 ($1,243 next) or above $1,510 (June floor reclaimed).

## Data behind the call (as of 2026-12-06 ~10:15 CST)

- ETH ~$1,336–1,354; Dec 5: open $1,414, high $1,429, low $1,243, close $1,330 (-6%)
- 7 days -19%, 30 days -42%; 14-day RSI 17.8 (deeply oversold)
- Record $3.76B crypto liquidations on Dec 4; US spot ETH ETFs: $364.7M net outflows Nov 30–Dec 4
- Support $1,300 / $1,312 pivot; resistance $1,432 (Donchian midpoint), $1,510 (June floor), $1,592 (24h high)
- Next macro catalyst is the Fed decision on Dec 9 — nothing scheduled for Dec 7, so the day is driven by positioning, not news

This is a free text-only forecast entry: no money, no trade, no bet.

## Run it

```sh
python3 main.py
```

## Files

- `main.py` — entrypoint; writes `/output/entry.txt`
- `LICENSE` — MIT
