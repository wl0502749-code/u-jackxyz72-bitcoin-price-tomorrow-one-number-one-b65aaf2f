#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact Bitcoin price call, plus one sentence of concrete
reasoning, to /output/entry.txt.

Call (grounded 2026-12-06 ~07:00 UTC): BTC crashed from ~$59k on Dec 3 to a
washout low near $40,800 on Dec 4, then stabilised around $43,900-$44,200 on
Dec 6 as dip buyers stepped back in; the Dec 5 daily close was $45,028, so
the market is still well below that level and drifting, not reclaiming it.
The call is a modest bounce into the Dec 6 daily close (00:00 UTC Dec 7),
driven by dip-buying flow and short covering, without claiming a full
recovery.
"""

import os
import re

ENTRY_TEXT = (
    "$44,500 for the Binance BTC/USDT daily close at 00:00 UTC on "
    "7 December 2026. "
    "Dip-buying flow returns after the washout low, and short covering "
    "into the close carries price back up to this level."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    # Exactly one price in the text: a range or several prices is not a call.
    assert len(re.findall(r"\$[\d,]+", text)) == 1, "entry must name one price"
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
