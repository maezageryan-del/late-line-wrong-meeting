#!/usr/bin/env python3
"""Write the one-line late excuse for make.fun bounty
u-adzinsyariif-late-line-big-laugh-5cda898d to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network. The line is 83 characters / 85 bytes:
short enough to win the byte tiebreak against the field's longer lines,
and written with no trailing newline so entry.txt holds exactly the line.
"""
import os

LINE = "Sorry I'm late — I was on time. Wrong meeting. Lovely people. None of them knew me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.count("\n") == 0, "entry must be a single line"

if __name__ == "__main__":
    main()
