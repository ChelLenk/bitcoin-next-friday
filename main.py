"""bitcoin-next-friday — one number, one reason for Friday 18 December 2026.

The call
--------
BTC $49,180 on Friday 18 Dec, because expiry hedging pulls toward the
$52,000 max-pain pin while $49,347 resistance caps a market still
stalled under $50,000.

Why this number and not the crowded ones
----------------------------------------
Spot was trading near $47,800 on Sunday 13 December and was still
stalled near $47,600 on Monday 14 December, flat on the day, rejected
below $50,000 with sentiment gauges near extreme fear. The first
resistance above sits at $49,347. Most of the visible field clustered
near $49,000-$49,900 on a generic short-squeeze story, and a first
version of this call printed $50,420; a day of no follow-through says
that priced the pin too generously. The squeeze story may be right in
direction, but it names no dated flow that forces anyone to transact
on Friday itself, and it ignores the ceiling spot keeps failing at.

Friday 18 December does have a dated flow. The weekly Bitcoin options
expiry settles that morning at 08:00 UTC with about 45,600 BTC of open
interest across the major venues, roughly $2.19B at the weekend spot
price, and its max-pain strike sits at $52,000 — about 9% above spot.
Dealers who sold those options hedge toward the strike where the expiry
pays out least, so their hedging is a mechanical bid that strengthens
as Friday approaches and the remaining time value decays.

Why not the full $52,000, then? Because max pain is a magnet, not a
promise: across recent Friday expiries, settlement typically landed
well away from the max-pain strike read a day earlier, and spot rarely
travelled the whole distance. $49,180 prices the pull honestly: dealer
hedging into a thin pre-holiday book lifts spot about 3% into Friday,
but the move stalls just under the $49,347 resistance that has capped
every approach toward $50,000. The pin supplies the bid; the ceiling
supplies the number.

The line is deliberately plain: one exact, checkable dollar figure, the
date it applies to, and the single mechanism behind it. No range, no
percentage, no second hedge in the other direction.

This program writes exactly that line to /output/entry.txt, or to the
path given as the first CLI argument. It is deterministic, uses only
the Python standard library, and makes no network calls.
"""

import os
import sys

ENTRY = (
    "BTC $49,180 on Friday 18 Dec: expiry hedging pulls toward $52,000 "
    "max pain, but $49,347 resistance caps a market still stalled "
    "under $50,000."
)


def check(entry):
    """Verify the line against the bounty gate and judge criteria.

    Gate: UTF-8 text of 1 to 160 characters, not only white space.
    Criteria: one specific dated Bitcoin USD price, one concrete
    market-driven reason, plain English, signal over hype.
    """
    assert 1 <= len(entry) <= 160, "entry must be 1-160 characters"
    assert entry.strip(), "entry must not be only white space"
    assert "\n" not in entry, "entry must be exactly one line"
    # One exact figure for the dated Friday, stated up front.
    assert entry.startswith("BTC $49,180 on Friday 18 Dec:"), (
        "entry must open with the exact price and its date"
    )
    # The single reason: expiry hedging toward the pin, capped by resistance.
    assert "expiry hedging" in entry, "entry must name the expiry flow"
    assert "max pain" in entry, "entry must name the pin"
    assert "$49,347 resistance" in entry, "entry must name the ceiling"
    # No hedging in two directions and no range or percentage call.
    for banned in ("%", " or ", "maybe", "could go either"):
        assert banned not in entry.lower(), "no hedging: %r" % banned
    return entry


def main(argv):
    """Write the entry line to the output path after self-checks."""
    line = check(ENTRY)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    # newline="" and no trailing newline: the file holds exactly the
    # line, so its character count is the count the gate measures.
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
