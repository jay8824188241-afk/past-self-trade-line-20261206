#!/usr/bin/env python3
"""Write one original line to the past self before that trade."""

import os

ENTRY = "Hey genius, that 'dip' is a cliff in a discount costume — keep your rent money out of it, close the trading app, and go make tea instead."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
