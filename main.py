#!/usr/bin/env python3
"""Write Santa's excuse for delivering the wrong gift."""

import os


LINE = (
    "Ho ho ho! Sorry about the socks — I checked my list twice, "
    "but the second time was purely for dramatic effect."
)


def main() -> None:
    # Competition gate: one line of UTF-8 text, 1 to 200 characters.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
