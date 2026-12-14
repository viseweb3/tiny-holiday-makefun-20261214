#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — one invented holiday, inside 140 characters."""

import os

ENTRY = (
    "Tiny Triumph Day: applaud one embarrassingly small win out loud — "
    "both socks found, that email answered, the plant still alive."
)


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters, over the 140 limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
