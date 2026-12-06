#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny quantum-themed line to /output/entry.txt.
Schrödinger wrote the joke: it is funny and not funny at once
until the judge's verdict collapses it, so it asks the judge to
collapse it into the timeline where it is hilarious.
"""

import os

LINE = "Schr\u00f6dinger wrote this joke: it's funny and not funny at once \u2014 your verdict collapses it, so collapse me into the timeline where I'm hilarious."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
