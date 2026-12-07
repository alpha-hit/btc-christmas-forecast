#!/usr/bin/env python3
"""BTC Christmas Day 2026 forecast.

A small, deterministic model: start from the observed price, apply a mild
daily drift for the days left until Christmas, and widen the result by a
volatility band. No network access, no randomness, no external data.
"""

import os

# --- Stated assumptions (constants) ---------------------------------------
START_PRICE_USD = 47775        # BTC/USD observed 2026-12-07, after the bounce
DAYS_TO_CHRISTMAS = 18         # 2026-12-07 -> 2026-12-25
DAILY_DRIFT = 0.0025           # +0.25% per day: forced selling exhausts,
                               # the 9 Dec Fed decision steadies risk appetite
VOLATILITY_BAND = 0.16         # +/-16% band: recent daily ranges ran 6-22%
DEC_5_LOW_USD = 40800          # the quantum-scare flush low BTC bounced from

# --- Computation ------------------------------------------------------------
# Compound the drift over the days left, then widen by the volatility band.
point = START_PRICE_USD * (1 + DAILY_DRIFT) ** DAYS_TO_CHRISTMAS
low = point * (1 - VOLATILITY_BAND)
high = point * (1 + VOLATILITY_BAND)

# Sanity guard: the forecast must sit above the flush low it reasons from.
assert low > DEC_5_LOW_USD, "range low must clear the Dec 5 flush low"


def fmt(price):
    # Round to the nearest $500: precise enough to be a call, coarse enough
    # to be honest about an 18-day crypto forecast.
    return f"${round(price / 500) * 500:,}"


LINE = (
    f"Christmas Day 2026: BTC {fmt(point)} (range {fmt(low)}-{fmt(high)}) -- "
    f"after the quantum-scare flush to ${DEC_5_LOW_USD:,}, forced selling "
    f"exhausts, the 9 Dec Fed decision steadies risk appetite, and the bounce "
    f"from ${START_PRICE_USD:,} grinds higher into thin holiday liquidity "
    f"rather than retesting the lows."
)


def main():
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
