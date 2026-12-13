#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes the one-liner to /output/entry.txt (gate: 1-120 UTF-8 characters).
"""

import os

LINE = (
    "I asked my AI coworker for a quick summary; "
    "it sent 14 pages and invented a colleague named Greg."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
