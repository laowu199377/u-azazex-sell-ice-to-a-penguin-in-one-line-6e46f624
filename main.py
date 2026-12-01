"""Sell Ice to a Penguin in One Line — entry writer.

Writes a single sales pitch line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The line must satisfy the competition gate:
UTF-8 text of 1-199 characters, not only whitespace.
"""

import os
import sys

LINE = (
    "Why chew the colony's free ice - shared with ten thousand neighbours "
    "and tasting faintly of feet - when you can own a hand-chipped glacier "
    "cube, vintage 2019 snowfall, delivered to your iceberg?"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate checks: 1-199 characters, no newline, no edge whitespace.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline or carriage return"
    assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"
    assert LINE.strip(), "line must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
