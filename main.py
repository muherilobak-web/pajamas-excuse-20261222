#!/usr/bin/env python3
"""Write a one-line excuse for wearing pajamas all day."""

import os

EXCUSE = (
    "I tried real clothes for exactly four minutes, but the waistband "
    "started asking about my five-year plan, so I changed back into a "
    "garment with zero expectations."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
