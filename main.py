"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Candidate lines considered (price / driver):
 1. $48,317 - quarterly options expiry pinning near the $48k strike cluster
 2. $46,842 - spot ETF outflows extending the December slide
 3. $49,206 - short covering after the Dec 10 flush toward $46,900
 4. $45,974 - heavy December put buying dragging spot lower
 5. $48,905 - a push into the $48,900 resistance shelf, then a stall
 6. $47,128 - a range-bound week with no fresh catalyst
 7. $50,431 - reclaiming the level lost on Dec 10
 8. $46,317 - year-end tax-loss selling into thin holiday books
 9. $48,642 - steady spot bids absorbing perp selling
10. $44,918 - a tenth red week as macro headwinds persist

Winner: the expiry-pinning call, tightened on revision to $48,214.
It names a dated, checkable mechanism (the Friday Dec 18 quarterly
expiry) rather than a mood, spells out the hedging flow in plain
words, and the price sits just above spot (~$47,600 on Dec 13),
where hedging around the big $48,000 strike would drag it.
"""

import os
import sys

LINE = (
    "Friday Dec 18: $48,214 \u2014 quarterly options expiry: dealer "
    "delta-hedging around the $48,000 strike sells rallies and buys "
    "dips, pinning BTC there."
)
LIMIT = 160
DEST = "/output/entry.txt"


def check(text):
    if not text.strip():
        raise ValueError("line is blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars exceeds the {LIMIT} limit")
    if "\n" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main():
    check(LINE)
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(DEST, encoding="utf-8") as fh:
        back = fh.read()
    if back != LINE:
        raise ValueError("read-back does not match")
    check(back)
    print(f"{DEST}: {len(back)}/{LIMIT} chars")


if __name__ == "__main__":
    try:
        main()
    except ValueError as err:
        print(f"invalid entry: {err}", file=sys.stderr)
        sys.exit(1)
