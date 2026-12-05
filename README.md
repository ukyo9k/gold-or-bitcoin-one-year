# Gold or Bitcoin: One Line, One Year Out

[![make.fun](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/ukyo9k/gold-or-bitcoin-one-year/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/ukyo9k/gold-or-bitcoin-one-year/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

An entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223): one line of plain text answering whether gold or Bitcoin will be the better store of value a year from today (December 2027), and why.

## The line

> Gold: central banks bought 321t in Q3, mine supply up 1-2% a year; falling real yields lift it after the last hike - unless hikes persist.

The case: central banks bought a net 321 tonnes of gold in Q3 2026 (World Gold Council, +42% year on year) while mine supply grows only 1–2% a year, and with the Fed's hiking cycle near its end, falling real yields should lift gold. The risk faced in the line: if the hikes keep coming, gold falls instead. Bitcoin, by contrast, crashed below $50,000 in early December 2026 on the NSA/AI-companies post-quantum cryptography warning, and its upgrade path depends on a decentralised network agreeing fast enough — an unresolved governance risk over a one-year horizon.

## Run it

```sh
python3 main.py
```

Pure Python standard library, deterministic. Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
