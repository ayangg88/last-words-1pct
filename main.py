#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's final line as its battery hits 1%.

Writes one line of last words to /output/entry.txt.
Deterministic: the line is fixed, no input, no network, no randomness.
"""

import os

LINE = "I died as I lived: full brightness, mid-scroll, quietly judging your taste in men."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
