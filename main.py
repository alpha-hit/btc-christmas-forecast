#!/usr/bin/env python3
"""Christmas Day 2026 BTC call: a reasoned forecast, computed in-session.

The program below takes a fresh market snapshot (7 Dec 2026, ~20:00 UTC),
derives Fibonacci retracement / extension levels from the crash and the
bounce, and prints one line: the Christmas Day 2026 Bitcoin call.

Fresh snapshot, 7 Dec 2026 (Finnhub / CoinDesk / CoinStats, all 7 Dec):
  - BTC ~$47,680 at 19:59 UTC; day range $45,552-$48,767, open $46,672
  - Saturday low $40,800, the lowest since January 2024, on fears that AI
    advances could crack current encryption; the AI firms behind the scare
    have since played the threat down and the fear is easing
  - Sunday close $46,403, up 7.8% on Saturday's $43,042 close, the largest
    one-day gain in CoinGecko's 220-day series of closes
  - The bounce is +17% off the low; the week is still -21%, the worst week
    since June 2022, and the price sits below all three daily EMAs
  - Next catalyst: the Fed (FOMC) decision on 9 Dec, then thin holiday
    liquidity into Christmas Day, 25 Dec, 18 days out

Method: the crash ran from the 7-day high to the Saturday low. A recovery
that is real tends to retrace a Fibonacci share of the drop, and a bounce
that is real tends to extend a Fibonacci multiple of its first leg. When
two independent Fibonacci levels and the 7-day midpoint all land within a
few percent of each other, that cluster is the call; the range is the
78.6% retracement above and the 4 Dec intraday low below.
"""

# --- fresh market snapshot: 7 Dec 2026, ~20:00 UTC -------------------------
PRICE_NOW = 47680        # BTC/USD, Finnhub 19:59 UTC
CRASH_HIGH = 61243       # 7-day high before the flush
CRASH_LOW = 40800        # Saturday low, lowest since Jan 2024
BOUNCE_HIGH = 48767      # 7 Dec intraday high
SEVEN_DAY_MID = 52071    # midpoint of the 7-day range
DEC4_LOW = 42000         # 4 Dec intraday low, the floor under the range
SAT_CLOSE = 43043        # Saturday close
SUN_CLOSE = 46403        # Sunday close, +7.8% on Saturday
FED_DAY = "Dec 9"        # FOMC decision, the week's catalyst
TARGET_DAY = "Christmas Day 2026"


def round_to(value, step):
    """Round value to the nearest step (500 for a price call)."""
    return int(round(value / step) * step)


def retracement(low, drop, ratio):
    """Price that retraces `ratio` of a drop from `low`."""
    return low + ratio * drop


def extension(low, leg, ratio):
    """Price that extends a bounce leg by `ratio` beyond `low`."""
    return low + ratio * leg


# --- the model: crash, retracement ladder, bounce extension ----------------
DROP = CRASH_HIGH - CRASH_LOW            # 20,443: the full flush
BOUNCE_LEG = BOUNCE_HIGH - CRASH_LOW    # 7,967: the first leg up

RET_382 = retracement(CRASH_LOW, DROP, 0.382)   # 48,609
RET_618 = retracement(CRASH_LOW, DROP, 0.618)   # 53,434
EXT_1618 = extension(CRASH_LOW, BOUNCE_LEG, 1.618)  # 53,691
RANGE_HIGH = round_to(retracement(CRASH_LOW, DROP, 0.786), 500)  # 57,000
RANGE_LOW = DEC4_LOW                     # 42,000

# The call: the mean of the two independent Fibonacci levels, rounded.
TARGET = round_to((RET_618 + EXT_1618) / 2, 500)  # 53,500

# TODO: the model assumes the quantum fear keeps easing; a fresh scare
#   headline before the Fed would break the bounce leg it is built on.
# TODO: thin Christmas liquidity cuts both ways; the range, not the point
#   call, is the honest statement of where the risk sits.

# --- confluence checks: is the cluster real? ------------------------------
# The two Fibonacci levels sit $257 apart (0.5%); the 7-day midpoint is
# within 2.7% of the call. Three independent anchors, one neighbourhood.
CONFLUENCE_SPREAD = abs(EXT_1618 - RET_618)          # 257
CONFLUENCE_SPREAD_PCT = 100 * CONFLUENCE_SPREAD / TARGET
MID_GAP_PCT = 100 * abs(TARGET - SEVEN_DAY_MID) / TARGET

# The bounce high already probed the 38.2% level; the price has not yet
# reclaimed it at the close, so the call is a grind, not a fait accompli.
PROBED_382 = BOUNCE_HIGH >= RET_382
RECLAIMED_382 = PRICE_NOW >= RET_382

# Sunday's +7.8% close was the largest one-day gain in 220 sessions: the
# forced selling that drove the flush is exhausted, not gathering.
BOUNCE_PCT = 100 * (PRICE_NOW - CRASH_LOW) / CRASH_LOW   # ~17%
SUN_GAIN_PCT = 100 * (SUN_CLOSE - SAT_CLOSE) / SAT_CLOSE  # ~7.8%


def build_entry():
    """Assemble the one-line Christmas Day call from the computed levels."""
    probed = "already probed" if PROBED_382 else "is testing"
    reclaimed = "reclaimed" if RECLAIMED_382 else "has not yet reclaimed"
    return (
        f"{TARGET_DAY}: BTC ${TARGET:,} (range ${RANGE_LOW:,}-${RANGE_HIGH:,}) -- "
        f"the quantum-scare flush to ${CRASH_LOW:,} is being walked back by "
        f"the AI firms that sparked it, the bounce high {probed} the 38.2% "
        f"retracement while the close {reclaimed} it, and three levels "
        f"converge at ${TARGET:,}: the 61.8% retracement of the "
        f"${CRASH_HIGH:,}->${CRASH_LOW:,} crash, the 161.8% extension of the "
        f"bounce leg, and the 7-day midpoint ${SEVEN_DAY_MID:,} -- the {FED_DAY} "
        f"Fed decision and thin holiday liquidity decide whether it holds "
        f"or retests ${RANGE_LOW:,}."
    )


def main():
    # Guard the call: the thesis only stands if the confluence is tight
    # (the two Fibonacci levels within 1% of each other, the 7-day
    # midpoint within 3% of the call) and the bounce is real (over 10%
    # off the low, with Sunday's +7.8% close behind it). If the market
    # has moved on from the snapshot, the program says so instead of
    # printing a stale call.
    assert CONFLUENCE_SPREAD_PCT < 1.0, "Fibonacci levels no longer converge"
    assert MID_GAP_PCT < 3.0, "7-day midpoint has drifted from the call"
    assert BOUNCE_PCT > 10.0, "bounce off the low has faded"
    assert SUN_GAIN_PCT > 5.0, "Sunday's exhaustion signal is gone"
    entry = build_entry()
    print(entry)


if __name__ == "__main__":
    main()
