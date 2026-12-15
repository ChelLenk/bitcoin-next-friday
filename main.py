"""bitcoin-next-friday — one number, one reason for Friday 18 December 2026.

The call
--------
BTC $45,480 on Friday 18 Dec, because expiry hedging only steadies
spot near $45,300 while sellers who missed the $47,600 exit cap
the bounce before the $46,000 round number.

Why this number and not the crowded ones
----------------------------------------
Spot held near $47,600 over the weekend, then broke down hard:
Tuesday 15 December it printed a $43,675 low and was still only near
$45,370 on Tuesday evening and $45,307 early Wednesday, down on
the week with the market in a steep slide and no recovery bid yet. An earlier version of this call printed $49,180 on a
$52,000 max-pain pull capped by $49,347 resistance; that priced a
ceiling spot is now nowhere near. The breakdown changed the map:
$47,600, the level that held all weekend, is broken support, and
broken support is the first ceiling any bounce has to clear.

Friday 18 December still has the dated flow. The weekly Bitcoin
options expiry settles that morning at 08:00 UTC with about 45,600
BTC of open interest across the major venues, and its max-pain
strike sits at $52,000. Dealers who sold those options hedge toward
the strike where the expiry pays out least, so their hedging is a
mechanical bid that strengthens as Friday approaches. That bid is
real, but at this distance from the pin it buys a bounce, not a
recovery: it lifts spot off the low into Friday, and then sellers
who missed the exit at $47,600 meet it there.

$45,480 prices that honestly: barely above early-Wednesday spot,
because a bid that could not lift price off $45,300 on Tuesday is
not going to carry it through $46,000 by Friday; it only keeps the
low from being retested into the expiry.
The expiry supplies the bid; the broken support supplies the cap.
One exact, checkable dollar figure, the date it applies to, and the
single mechanism behind it. No range, no percentage, no second
hedge in the other direction.

This program writes exactly that line to /output/entry.txt, or to the
path given as the first CLI argument. It is deterministic, uses only
the Python standard library, and makes no network calls.
"""

import os
import sys

ENTRY = (
    "BTC $45,480 on Friday 18 Dec: expiry hedging steadies spot near "
    "$45,300, but trapped sellers cap the bounce below $46,000."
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
    assert entry.startswith("BTC $45,480 on Friday 18 Dec:"), (
        "entry must open with the exact price and its date"
    )
    # The single reason: expiry hedging steadies spot near $45,300,
    # and trapped sellers cap the bounce below $46,000.
    assert "expiry hedging" in entry, "entry must name the expiry flow"
    assert "$45,300" in entry, "entry must name current spot"
    assert "below $46,000" in entry, "entry must name the ceiling"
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
