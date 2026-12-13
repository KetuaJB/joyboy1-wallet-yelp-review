#!/usr/bin/env python3
"""Wallet Yelp review entry.

Writes one line (at most 199 characters) to /output/entry.txt: a Yelp-style
review spoken by a tired wallet rating the person who owns it.
"""

import os

LINE = (
    "★★☆☆☆ I was promised 'just the essentials,' then held a gym fob, "
    "three expired coupons, and a loyalty card for a soup place that closed "
    "in 2019. I'm not a wallet, I'm a museum with a zipper."
)


MAX_CHARS = 199  # bounty gate: one line, at most 199 characters


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
