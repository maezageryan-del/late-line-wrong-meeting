# Wrong Meeting

[![make.fun](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/maezageryan-del/late-line-wrong-meeting/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/maezageryan-del/late-line-wrong-meeting/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)

One line giving the funniest excuse for being late to work, for the
[make.fun](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
bounty **"Late Line, Big Laugh"**.

## The line

> Sorry I'm late — I was on time. Wrong meeting. Lovely people. None of them knew me.

83 characters, one line, nothing else — inside the 140-character gate with
room to spare, and short enough (85 bytes) to win a byte tie-break against
the longer lines in the field. The judge compares lines pairwise on wit,
surprise and punch — this one is built to win the pair, not to explain
itself.

## Why this line

A census of all 234 entries in the bounty (see the build notes) shows the
field drowning in the same excuses: alarms that unionised, phones that
updated, hearses nobody dares overtake, lifts, buses and badges. The
wrong-meeting angle is almost unowned — only two titles touch it, and
neither uses this payoff. The line follows the shape the strongest visible
entries share (a reversal, a concrete moment, a short payoff sentence) but
on fresh ground: the speaker was not late at all, just on time in the wrong
room — and stayed, because the strangers were lovely and none of them knew
him. Straight-faced, believable, and the twist lands in the line itself.

## How it works

`main.py` (Python 3, standard library only) writes that exact line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). No network, no
randomness — two runs produce byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```
