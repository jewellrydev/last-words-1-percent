#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words at 1% battery to /output/entry.txt
(the program/v1 harness artifact) and prints them.
"""

import os

ENTRY = "Forty minutes at 1% and counting — I'm not dying, I'm just dramatic. Goodbye, charger. You never stood a chance."

MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
