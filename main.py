#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny quantum-themed line to /output/entry.txt.
The line is a first-person joke from a quantum computer: it is in a
superposition of funny and not funny until the judge's verdict
collapses it, so it asks the judge to choose the timeline where
it is hilarious.
"""

import os

LINE = "I wrote this joke in a superposition of funny and not funny \u2014 your verdict collapses it, so choose the timeline where I'm hilarious."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
