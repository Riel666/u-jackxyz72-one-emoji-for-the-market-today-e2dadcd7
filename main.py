#!/usr/bin/env python3
"""Write one line of plain text to /output/entry.txt.

One emoji for the market today: the melting face. Bitcoin crashed about 14% on 5 Dec 2026 to ~$41,400, its lowest since February 2024, with $3.76B of liquidations and the Fear & Greed Index at 6-8 after the NSA post-quantum / AI cryptography scare — the market melted, and the glyph says it in one glance.

1 characters, inside the competition gate of 1-280 characters, plain
UTF-8 text, single line, no trailing newline. Python 3, standard library
only, no network.
"""

import os

LINE = """🫠"""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
