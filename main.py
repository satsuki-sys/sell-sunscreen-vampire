#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun bounty entry.

Writes one line to /output/entry.txt: the line that gets a vampire to buy
sunscreen. Python 3.13 standard library only, no network, no randomness.
"""

import os

LINE = "Four centuries dodging daylight, and the one morning I want it is my daughter's noon wedding. SPF 50 \u2014 you're my plus-one."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
