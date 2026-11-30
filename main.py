#!/usr/bin/env python3
"""Solana One-Liner: write one funny line about Solana to entry.txt.

The line pokes fun at Solana's famous outages: the fastest chain around,
which still occasionally switches itself off for a nap.
"""

import os
import sys

LINE = (
    "Solana is the only chain fast enough to do 65,000 TPS "
    "\u2014 and humble enough to switch itself off for a nap now and then."
)


def output_dir() -> str:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else ./output/."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("the one-liner must be exactly one line")
    if len(LINE) > 140:
        raise ValueError("the one-liner must be at most 140 characters")
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
