"""bitcoin-next-friday — one number, one reason for Friday 18 December 2026.

The call
--------
BTC $50,420 on Friday 18 Dec, because that morning's options expiry pins
toward $52,000 max pain and pulls spot up without quite reaching the pin.

Why this number and not the crowded ones
----------------------------------------
Spot was trading near $47,800 on Sunday 13 December, roughly 10% higher
than a week earlier yet still rejected around the $48,000 test, with
sentiment gauges near extreme fear after a long run of weekly losses.
Most of the visible field clustered near $49,000-$49,900 on a generic
short-squeeze story. That story may be right in direction, but it names
no dated flow that forces anyone to transact on Friday itself.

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
travelled the whole distance. A call printed exactly at max pain reads
like the pin doing all the work. $50,420 instead prices in a strong
partial pull — a little over 60% of the distance from $47,800 spot to
the $52,000 pin — which is what dealer hedging into a thin pre-holiday
book can plausibly deliver, and it stays honest about the gap that
usually remains at settlement.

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
    "BTC $50,420 on Friday 18 Dec: that morning's $2.19B options expiry "
    "pins toward $52,000 max pain, pulling spot up but not all the way "
    "to the pin."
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
    assert entry.startswith("BTC $50,420 on Friday 18 Dec:"), (
        "entry must open with the exact price and its date"
    )
    # The single reason: the dated expiry and its max-pain pin.
    assert "options expiry" in entry, "entry must name the expiry"
    assert "max pain" in entry, "entry must name the pin"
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
