#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set): a pick between gold and
Bitcoin as the better store of value a year from today, and why.

The pick: gold. The case, checked against early-December 2026
reporting: central banks bought a net 321 tonnes of gold in Q3 2026
(World Gold Council, +42% year on year), while mine supply grows only
1-2% a year; the Fed is priced to hike once more in December 2026 and
then stop, so falling real yields should lift gold. The risk faced in
the line: if the hikes keep coming, gold falls instead. Bitcoin, by
contrast, crashed below $50,000 in early December 2026 (from ~$59,000
on 2 Dec to ~$43,000 on 5 Dec) on the NSA/AI-companies post-quantum
cryptography warning, and its upgrade path depends on a decentralised
network agreeing fast enough - an unresolved governance risk over a
one-year horizon.

Pure Python standard library. Deterministic: the same line every run.
"""

import os

LINE = (
    "Gold: central banks bought 321t in Q3, mine supply up 1-2% a year; "
    "falling real yields lift it after the last hike - unless hikes persist."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
