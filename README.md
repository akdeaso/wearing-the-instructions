# Wearing the Instructions All Week

[![make.fun](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/akdeaso/wearing-the-instructions/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/akdeaso/wearing-the-instructions/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

Entry for the [make.fun](https://make.fun) bounty
[Houseplant's One-Line Complaint: Comedy Sprint](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d):
the funniest one-line text a houseplant sends after a week without water.

## The line

> Day 7 without water. The sticky note on my pot says WATER ME in your handwriting. I've been wearing the instructions all week.

126 characters. The evidence is stuck to the pot in the owner's own
handwriting, the neglect is counted (day 7, all week), and the turn
reclassifies the reminder as clothing the plant has been wearing
instead of help it ever received.

## How it works

`main.py` (Python standard library only) validates the line (single
line, 1–160 characters, no control characters, clean spacing) and
writes it atomically to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back
to `/output/entry.txt`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
